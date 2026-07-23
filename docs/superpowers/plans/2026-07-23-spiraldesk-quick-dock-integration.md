# SpiralDesk Quick Dock and Final Integration Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add the bottom-centered `1x8` common-app dock, settings, tray/hotkey/startup integration, fullscreen behavior, packaging and final acceptance coverage.

**Architecture:** The quick dock uses pure slot and launch state in `SpiralDesk.Core`, Shell/window adapters in `SpiralDesk.Windows`, and a separate transparent WinUI/Composition window in `SpiralDesk.App`. Final integration keeps one organizer center and one dock across two monitors and all virtual desktops, with recovery and Shell behavior from earlier phases intact.

**Tech Stack:** .NET 8, C# 12, WinUI 3, Windows Composition, Win2D, CsWin32, Windows Shell APIs, MSIX or self-contained unpackaged publish

---

## File Map

- `SpiralDesk/src/SpiralDesk.Core/Dock/`: eight-slot dock model, pinned target validation and running-state view state.
- `SpiralDesk/src/SpiralDesk.Windows/Dock/`: Shell launch, shortcut resolution, Start menu target import and top-level window activation.
- `SpiralDesk/src/SpiralDesk.Windows/System/`: fullscreen detection, global hotkey, tray and startup registration adapters.
- `SpiralDesk/src/SpiralDesk.App/Dock/`: continuous glass dock window, drag/drop slots, running indicators and context menus.
- `SpiralDesk/src/SpiralDesk.App/Settings/`: compact settings panel launched from tray or organizer center.
- `SpiralDesk/installer/`: publish scripts and installation notes.
- `SpiralDesk/tests/SpiralDesk.Core.Tests/Dock/`: fast dock slot tests.
- `SpiralDesk/tests/SpiralDesk.Windows.Tests/Dock/`: adapter tests with fake window and Shell services.

### Task 1: Implement the Eight-Slot Dock Model

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Core/Dock/DockSlot.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Dock/DockTarget.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Dock/DockLayout.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Dock/DockPlacement.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Dock/DockLayoutTests.cs`

- [ ] **Step 1: Write failing dock model tests**

```csharp
public sealed class DockLayoutTests
{
    [Fact]
    public void Create_AlwaysHasEightSlots()
    {
        var layout = DockLayout.Empty;
        Assert.Equal(8, layout.Slots.Count);
        Assert.All(layout.Slots, slot => Assert.Null(slot.Target));
    }

    [Fact]
    public void Pin_RejectsNinthTarget()
    {
        var layout = DockLayout.Empty;
        for (var i = 0; i < 8; i++)
        {
            layout = layout.Pin(i, DockTarget.ForExecutable($@"C:\Apps\App{i}.exe"));
        }

        Assert.Throws<DockSlotUnavailableException>(() => layout.Pin(8, DockTarget.ForExecutable(@"C:\Apps\Overflow.exe")));
    }

    [Fact]
    public void Move_PreservesManualOrder()
    {
        var first = DockTarget.ForExecutable(@"C:\Apps\One.exe");
        var second = DockTarget.ForExecutable(@"C:\Apps\Two.exe");
        var layout = DockLayout.Empty.Pin(0, first).Pin(1, second).Move(1, 0);
        Assert.Equal(second, layout.Slots[0].Target);
        Assert.Equal(first, layout.Slots[1].Target);
    }
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter DockLayoutTests`

Expected: FAIL because dock model types do not exist.

- [ ] **Step 3: Implement immutable dock slots**

Create immutable records:

```csharp
namespace SpiralDesk.Core.Dock;

public sealed record DockTarget(string StableId, string DisplayName, string LaunchPath, string? Arguments, string? WorkingDirectory)
{
    public static DockTarget ForExecutable(string path) =>
        new($"exe:{Path.GetFullPath(path).ToLowerInvariant()}", Path.GetFileNameWithoutExtension(path), path, null, Path.GetDirectoryName(path));
}

public sealed record DockSlot(int Index, DockTarget? Target, bool IsRunning);

public sealed record DockLayout(IReadOnlyList<DockSlot> Slots)
{
    public static DockLayout Empty { get; } = new(Enumerable.Range(0, 8).Select(i => new DockSlot(i, null, false)).ToArray());
    public DockLayout Pin(int index, DockTarget target)
    {
        ValidateIndex(index);
        var slots = Slots.ToArray();
        slots[index] = slots[index] with { Target = target };
        return new DockLayout(slots);
    }

    public DockLayout Unpin(int index)
    {
        ValidateIndex(index);
        var slots = Slots.ToArray();
        slots[index] = slots[index] with { Target = null, IsRunning = false };
        return new DockLayout(slots);
    }

    public DockLayout Move(int fromIndex, int toIndex)
    {
        ValidateIndex(fromIndex);
        ValidateIndex(toIndex);
        var slots = Slots.ToArray();
        var sourceTarget = slots[fromIndex].Target;
        var targetTarget = slots[toIndex].Target;
        slots[fromIndex] = slots[fromIndex] with { Target = targetTarget };
        slots[toIndex] = slots[toIndex] with { Target = sourceTarget };
        return new DockLayout(slots);
    }

    private static void ValidateIndex(int index)
    {
        if (index is < 0 or > 7)
        {
            throw new DockSlotUnavailableException(index);
        }
    }
}

public sealed class DockSlotUnavailableException(int index) : InvalidOperationException($"Dock slot {index} is outside the fixed 0..7 range.");
```

The app must not add a ninth slot and must not auto-sort by usage frequency.

- [ ] **Step 4: Run dock Core tests**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter Dock`

Expected: PASS for slot count, pin, unpin and move tests.

- [ ] **Step 5: Commit dock model**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/Dock SpiralDesk/tests/SpiralDesk.Core.Tests/Dock
git commit -m "feat: model eight-slot quick dock"
```

### Task 2: Add Launch, Running-State and Window Activation Adapters

**Files:**
- Modify: `SpiralDesk/src/SpiralDesk.Windows/NativeMethods.txt`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Dock/DockTargetResolver.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Dock/DockLauncher.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Dock/RunningWindowIndex.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Dock/DockLauncherTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Dock/RunningWindowIndexTests.cs`

- [ ] **Step 1: Write failing adapter tests**

```csharp
[Fact]
public async Task Launch_WhenTargetIsNotRunning_UsesShellExecute()
{
    var shell = new RecordingShellLauncher();
    var windows = RunningWindowIndex.Empty;
    var launcher = new DockLauncher(shell, windows);

    await launcher.LaunchOrFocusAsync(DockTarget.ForExecutable(@"C:\Apps\Tool.exe"), CancellationToken.None);

    Assert.Equal(@"C:\Apps\Tool.exe", shell.LaunchedPath);
}

[Fact]
public void MostRecentWindow_ChoosesNewestVisibleTopLevelWindow()
{
    var index = new RunningWindowIndex(new[]
    {
        WindowSnapshot.Visible("older", "tool.exe", DateTimeOffset.UtcNow.AddMinutes(-2)),
        WindowSnapshot.Visible("newer", "tool.exe", DateTimeOffset.UtcNow)
    });

    Assert.Equal("newer", index.FindMostRecentForExecutable("tool.exe")!.WindowId);
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Windows.Tests --filter "DockLauncherTests|RunningWindowIndexTests"`

Expected: FAIL because dock Windows adapters do not exist.

- [ ] **Step 3: Implement Shell launch and window focus**

Append to `NativeMethods.txt`: `EnumWindows`, `GetWindowThreadProcessId`, `GetWindowText`, `IsIconic`, `ShowWindow`, `SetForegroundWindow`, `GetForegroundWindow`, `GetWindowLong`, `GetLastInputInfo`.

`DockTargetResolver` accepts `.exe`, `.lnk`, Start menu app shortcuts and spiral shortcut items. Resolve display name, launch path, arguments and working directory without starting the app.

`RunningWindowIndex` enumerates visible top-level windows, maps process executable names and paths, and records most recent foreground time. `DockLauncher.LaunchOrFocusAsync` launches through Shell when no visible window matches; otherwise restore minimized windows with `SW_RESTORE` and call `SetForegroundWindow` on the most recent match.

- [ ] **Step 4: Run dock Windows tests**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Windows.Tests --filter Dock`

Expected: PASS for fake Shell/window adapter tests. Manual foreground activation is verified in Task 7.

- [ ] **Step 5: Commit dock launch adapters**

```powershell
git add SpiralDesk/src/SpiralDesk.Windows/NativeMethods.txt SpiralDesk/src/SpiralDesk.Windows/Dock SpiralDesk/tests/SpiralDesk.Windows.Tests/Dock
git commit -m "feat: launch and focus quick dock targets"
```

### Task 3: Render the Bottom-Centered Continuous Glass Dock

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.App/Dock/DockWindow.xaml`
- Create: `SpiralDesk/src/SpiralDesk.App/Dock/DockWindow.xaml.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Dock/DockRenderer.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Dock/DockInputController.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Dock/DockViewModel.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Dock/DockPlacementTests.cs`

- [ ] **Step 1: Write failing placement tests**

```csharp
[Fact]
public void SnapToBottomCenter_UsesTargetDisplayWorkArea()
{
    var display = new DisplayInfo("right", false, new WorkArea(1920, 0, 2560, 1390, 1.5));
    var placement = DockPlacement.SnapBottomCenter(display, dockWidth: 560, dockHeight: 72, bottomMargin: 18);

    Assert.Equal("right", placement.DisplayId);
    Assert.Equal(1920 + (2560 - 560) / 2, placement.Left);
    Assert.Equal(1390 - 72 - 18, placement.Top);
}
```

- [ ] **Step 2: Run the placement test and verify it fails**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter DockPlacementTests`

Expected: FAIL because dock placement logic does not exist.

- [ ] **Step 3: Implement the dock window and renderer**

`DockWindow` is one borderless transparent non-taskbar window. The dock surface is a single continuous acrylic glass bar with fixed geometry: eight slots, `56 px` icon area, `8 px` internal gap, `16 px` horizontal padding, `72 px` height, and `8 px` corner radius. Each slot has a stable hit rectangle so hover and running indicators do not resize the bar.

`DockRenderer` draws the glass plate, icons and a small running light under running apps. Empty slots show a subtle plus glyph on hover only. `DockPlacement` snaps the window to bottom center of the selected monitor work area on launch and after dragging to another display.

- [ ] **Step 4: Implement drag/drop and context menu input**

`DockInputController` handles external file drops, spiral item drops, slot reorder drags, right-click unpin, open file location and properties. Dropping on an occupied slot swaps targets; dropping on an empty slot pins the target. Invalid targets show one concise inline toast and do not modify state.

- [ ] **Step 5: Manual dock visual verification**

Run: `dotnet run --project SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`

Expected: one `1x8` glass dock appears above the taskbar, centered on the selected monitor. Dragging the whole bar to another monitor snaps it to that monitor bottom center. Slot labels do not appear persistently; running lights stay aligned.

- [ ] **Step 6: Commit dock UI**

```powershell
git add SpiralDesk/src/SpiralDesk.App/Dock SpiralDesk/src/SpiralDesk.Core/Dock SpiralDesk/tests/SpiralDesk.Core.Tests/Dock
git commit -m "feat: render bottom-centered quick dock"
```

### Task 4: Add Fullscreen Auto-Hide and Edge Reveal

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Windows/System/FullscreenDetector.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Dock/DockVisibilityController.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/System/FullscreenDetectorTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Dock/DockVisibilityControllerTests.cs`

- [ ] **Step 1: Write failing visibility tests**

```csharp
[Fact]
public void FullscreenDetector_TreatsWorkAreaCoveringTopLevelWindowAsFullscreen()
{
    var display = new DisplayInfo("primary", true, new WorkArea(0, 0, 1920, 1040, 1.0));
    var window = WindowBounds.Visible("video", left: 0, top: 0, width: 1920, height: 1080);

    Assert.True(FullscreenDetector.IsFullscreen(window, display));
}

[Fact]
public void DockVisibility_RevealsWhenPointerNearBottomEdge()
{
    var controller = new DockVisibilityController(edgeRevealDistance: 4);
    controller.SetFullscreenActive(true);
    controller.UpdatePointer(new Point2D(960, 1038), new WorkArea(0, 0, 1920, 1040, 1.0));
    Assert.True(controller.IsVisible);
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter DockVisibilityControllerTests`

Expected: FAIL because fullscreen visibility logic does not exist.

- [ ] **Step 3: Implement fullscreen detection and reveal**

`FullscreenDetector` ignores SpiralDesk windows, cloaked windows and invisible windows. Treat a window as fullscreen when its bounds cover the monitor bounds or taskbar work area with a tolerance of `2 px`.

`DockVisibilityController` hides the dock when fullscreen is active on the dock's monitor. When the pointer reaches the bottom `4 px` of that monitor, show the dock with a shortened slide/fade animation; hide again after the pointer leaves the dock and edge zone for `500 ms`.

- [ ] **Step 4: Manual fullscreen verification**

Run a fullscreen video or game on the dock monitor while SpiralDesk is running.

Expected: the dock hides during fullscreen, does not steal focus, and reappears when the pointer touches the bottom edge.

- [ ] **Step 5: Commit fullscreen behavior**

```powershell
git add SpiralDesk/src/SpiralDesk.Windows/System SpiralDesk/src/SpiralDesk.App/Dock SpiralDesk/tests/SpiralDesk.Windows.Tests/System SpiralDesk/tests/SpiralDesk.Core.Tests/Dock
git commit -m "feat: hide quick dock during fullscreen apps"
```

### Task 5: Add Settings, Tray, Hotkey and Startup Integration

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.App/Settings/SettingsWindow.xaml`
- Create: `SpiralDesk/src/SpiralDesk.App/Settings/SettingsWindow.xaml.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Settings/SettingsViewModel.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/System/GlobalHotkeyService.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/System/StartupRegistration.cs`
- Modify: `SpiralDesk/src/SpiralDesk.App/Lifecycle/TrayHost.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Settings/SettingsViewModelTests.cs`

- [ ] **Step 1: Write failing settings tests**

```csharp
[Fact]
public void DefaultSettings_UseCtrlAltDAndSafeDelays()
{
    var settings = SettingsState.Default;
    Assert.Equal("Ctrl+Alt+D", settings.ToggleHotkey.DisplayText);
    Assert.Equal(TimeSpan.FromMilliseconds(200), settings.ExpandDelay);
    Assert.Equal(TimeSpan.FromMilliseconds(400), settings.CollapseDelay);
}

[Fact]
public void UpdateHotkey_RejectsPlainLetter()
{
    var vm = new SettingsViewModel(SettingsState.Default);
    Assert.False(vm.TrySetHotkey("D"));
    Assert.Equal("Ctrl+Alt+D", vm.State.ToggleHotkey.DisplayText);
}
```

- [ ] **Step 2: Run the settings tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter SettingsViewModelTests`

Expected: FAIL because settings types do not exist.

- [ ] **Step 3: Implement compact settings panel**

Settings include startup toggle, global hotkey, expand delay, collapse delay, animation speed, reduced motion, wallpaper contrast adaptation, restore desktop icons and exit. Persist them to `%LocalAppData%\SpiralDesk\settings.json` through `JsonStateStore` or a sibling `JsonSettingsStore` using the same atomic write rules.

The settings window is compact, non-modal, opened from tray or organizer center right-click. Use WinUI controls that match the setting type: toggles for binary settings, number boxes or sliders for delays and speed, and a hotkey capture button for the shortcut.

- [ ] **Step 4: Implement tray, hotkey and startup adapters**

`TrayHost` menu contains `展开/收起`, `设置`, `恢复桌面图标`, and `退出`. `GlobalHotkeyService` registers the default `Ctrl+Alt+D`, unregisters on exit, and reports conflicts without crashing. `StartupRegistration` writes or removes a current-user startup entry for the installed executable path.

- [ ] **Step 5: Manual system-entry verification**

Run: `dotnet run --project SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`

Expected: tray menu opens settings, `Ctrl+Alt+D` toggles the spiral, startup toggle changes the current-user registration, restore desktop icons calls the recovery coordinator, and exit restores the original Explorer icon visibility.

- [ ] **Step 6: Commit settings and system entries**

```powershell
git add SpiralDesk/src/SpiralDesk.App/Settings SpiralDesk/src/SpiralDesk.App/Lifecycle SpiralDesk/src/SpiralDesk.Windows/System SpiralDesk/tests/SpiralDesk.Core.Tests/Settings
git commit -m "feat: add settings tray hotkey and startup integration"
```

### Task 6: Persist Integrated Layout and State

**Files:**
- Modify: `SpiralDesk/src/SpiralDesk.Core/State/AppState.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/State/AppStateMigration.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/State/AppStateMigrationTests.cs`

- [ ] **Step 1: Write failing migration tests**

```csharp
[Fact]
public void Migrate_FromFoundationState_AddsDockAndSettingsDefaults()
{
    var oldJson = """
    {"schemaVersion":1,"spiralZoom":1.0,"hubX":0.5,"hubY":0.5,"displayId":"primary","itemOrder":[],"dockSlots":[null,null,null,null,null,null,null,null]}
    """;

    var migrated = AppStateMigration.LoadAndMigrate(oldJson);

    Assert.Equal(2, migrated.SchemaVersion);
    Assert.Equal(8, migrated.DockSlots.Count);
    Assert.Equal("Ctrl+Alt+D", migrated.Settings.ToggleHotkey.DisplayText);
}
```

- [ ] **Step 2: Run the migration tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter AppStateMigrationTests`

Expected: FAIL because schema version `2` migration does not exist.

- [ ] **Step 3: Implement schema version 2**

Extend `AppState` with hub placement, spiral zoom, manual item order, dock placement, dock slots, settings, animation preference and display ids. `AppStateMigration` reads schema version `1` and produces schema version `2` without dropping user order or hub position. Unknown future versions load safe defaults only after preserving the original file as `layout.unsupported-{UTC timestamp}.json`.

- [ ] **Step 4: Run state tests**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter State`

Expected: PASS for atomic storage, corruption recovery and migration tests.

- [ ] **Step 5: Commit integrated state**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/State SpiralDesk/tests/SpiralDesk.Core.Tests/State
git commit -m "feat: persist integrated SpiralDesk layout state"
```

### Task 7: Package and Run Final Acceptance

**Files:**
- Create: `SpiralDesk/installer/publish-unpackaged.ps1`
- Create: `SpiralDesk/installer/README.md`
- Create: `SpiralDesk/docs/manual-acceptance.md`
- Modify: `SpiralDesk/README.md`

- [ ] **Step 1: Add deterministic publish script**

Create `SpiralDesk/installer/publish-unpackaged.ps1`:

```powershell
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$publishDir = Join-Path $root 'artifacts\publish\win-x64'

dotnet publish (Join-Path $root 'src\SpiralDesk.App\SpiralDesk.App.csproj') `
  -c Release `
  -r win-x64 `
  --self-contained true `
  -p:WindowsAppSDKSelfContained=true `
  -p:PublishSingleFile=false `
  -o $publishDir

Write-Output "published=$publishDir"
```

- [ ] **Step 2: Add manual acceptance checklist**

Create `SpiralDesk/docs/manual-acceptance.md` with these checkboxes:

```markdown
# SpiralDesk Manual Acceptance

- [ ] Existing desktop file paths and contents are unchanged after launch and exit.
- [ ] Explorer icon visibility returns to the pre-launch state after normal exit.
- [ ] Explorer icon visibility returns to the pre-launch state after killing `SpiralDesk.App.exe`.
- [ ] New user desktop file appears in the spiral without restart and pulses the organizer center.
- [ ] Public desktop item appears once and is not duplicated.
- [ ] This PC and Recycle Bin open through native Shell behavior.
- [ ] Native context menu, rename, delete to Recycle Bin and properties match Explorer behavior.
- [ ] Spiral expands from the organizer center after hover, locks on click, collapses on `Esc`, and zooms with the wheel.
- [ ] Search starts from direct typing while expanded and `Esc` clears search before collapse.
- [ ] 80 items remain clickable and non-overlapping at usable zoom limits.
- [ ] Organizer center and dock remain visible after display, DPI and virtual desktop changes.
- [ ] Dock stays exactly `1x8`, snaps bottom center, supports drag reorder and right-click unpin.
- [ ] Fullscreen video or app hides the dock, and bottom-edge pointer reveal works.
- [ ] `Ctrl+Alt+D`, tray menu, settings, startup toggle and restore command work.
```

- [ ] **Step 3: Run automated release verification**

```powershell
dotnet test SpiralDesk/SpiralDesk.sln -c Release
dotnet build SpiralDesk/SpiralDesk.sln -c Release
powershell -ExecutionPolicy Bypass -File SpiralDesk/installer/publish-unpackaged.ps1
```

Expected: tests PASS, build exits `0`, and publish prints a path ending in `SpiralDesk\artifacts\publish\win-x64`.

- [ ] **Step 4: Run manual acceptance**

Run the published executable from `SpiralDesk/artifacts/publish/win-x64/SpiralDesk.App.exe`. Complete every checkbox in `SpiralDesk/docs/manual-acceptance.md`. Record display count, DPI values and Windows build number at the bottom of the file.

- [ ] **Step 5: Commit packaging and acceptance docs**

```powershell
git add SpiralDesk/installer SpiralDesk/docs/manual-acceptance.md SpiralDesk/README.md
git commit -m "chore: package SpiralDesk and document acceptance"
```

## Phase Exit Check

Run:

```powershell
dotnet test SpiralDesk/SpiralDesk.sln -c Release
powershell -ExecutionPolicy Bypass -File SpiralDesk/installer/publish-unpackaged.ps1
git status --short
```

Expected: automated tests PASS, publish succeeds, manual acceptance is complete, and the worktree is clean. Do not call the product finished until crash recovery has been tested after a forced process kill and the Explorer icon visibility matches the state that existed before launch.
