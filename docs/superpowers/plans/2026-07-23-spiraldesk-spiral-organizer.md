# SpiralDesk Spiral Organizer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the safe placeholder hub with the real draggable organizer center, smooth center-origin spiral expansion, wheel zoom, search, native Shell operations and multi-display-aware placement.

**Architecture:** The spiral feature is split into pure layout and ordering code in `SpiralDesk.Core`, Windows integration adapters in `SpiralDesk.Windows`, and WinUI/Composition presentation in `SpiralDesk.App`. Rendering consumes immutable item snapshots from the foundation phase; file operations are delegated back to Shell adapters so desktop files keep their original locations.

**Tech Stack:** .NET 8, C# 12, WinUI 3, Windows Composition, Win2D `1.4.0`, CsWin32, xUnit, Windows Shell APIs

---

## File Map

- `SpiralDesk/src/SpiralDesk.Core/Spiral/`: spiral layout, item ordering, search and interaction state.
- `SpiralDesk/src/SpiralDesk.Core/Display/`: monitor work-area model and safe-position math.
- `SpiralDesk/src/SpiralDesk.Windows/Display/`: Win32 monitor, DPI, work-area and virtual desktop adapters.
- `SpiralDesk/src/SpiralDesk.Windows/Shell/`: Shell icon extraction, native open, context menu, rename, delete and drag/drop operations.
- `SpiralDesk/src/SpiralDesk.App/Spiral/`: transparent organizer window, Composition/Win2D renderer and input controller.
- `SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral/`: deterministic layout, ordering, zoom and search tests.
- `SpiralDesk/tests/SpiralDesk.Windows.Tests/Shell/`: adapter tests with opt-in real Shell integration.

### Task 1: Add Spiral Layout Geometry

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Core/Display/WorkArea.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Spiral/SpiralLayoutOptions.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Spiral/SpiralLayoutItem.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Spiral/SpiralLayoutEngine.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral/SpiralLayoutEngineTests.cs`

- [ ] **Step 1: Write failing geometry tests**

```csharp
public sealed class SpiralLayoutEngineTests
{
    [Fact]
    public void Arrange_WithEightyItems_KeepsHitTargetsInsideWorkArea()
    {
        var items = Enumerable.Range(0, 80).Select(i => new SpiralLayoutItem($"item-{i}", 1.0)).ToArray();
        var layout = new SpiralLayoutEngine().Arrange(
            items,
            new WorkArea(0, 0, 1920, 1040, 1.0),
            new Point2D(960, 520),
            SpiralLayoutOptions.Default);

        Assert.Equal(80, layout.Count);
        Assert.All(layout, node =>
        {
            Assert.True(node.HitBounds.Left >= 0);
            Assert.True(node.HitBounds.Top >= 0);
            Assert.True(node.HitBounds.Right <= 1920);
            Assert.True(node.HitBounds.Bottom <= 1040);
        });
    }

    [Fact]
    public void Arrange_NearRightEdge_ExpandsTowardInterior()
    {
        var items = Enumerable.Range(0, 12).Select(i => new SpiralLayoutItem($"item-{i}", 1.0)).ToArray();
        var layout = new SpiralLayoutEngine().Arrange(
            items,
            new WorkArea(0, 0, 1920, 1040, 1.0),
            new Point2D(1870, 520),
            SpiralLayoutOptions.Default);

        Assert.All(layout.Skip(1), node => Assert.True(node.Center.X < 1870));
    }

    [Fact]
    public void Arrange_ZoomOut_ShowsWiderRangeWithSmallerIcons()
    {
        var items = Enumerable.Range(0, 30).Select(i => new SpiralLayoutItem($"item-{i}", 1.0)).ToArray();
        var normal = SpiralLayoutOptions.Default with { Zoom = 1.0 };
        var zoomedOut = SpiralLayoutOptions.Default with { Zoom = 0.65 };
        var engine = new SpiralLayoutEngine();

        var normalLayout = engine.Arrange(items, new WorkArea(0, 0, 1920, 1040, 1.0), new Point2D(960, 520), normal);
        var zoomedLayout = engine.Arrange(items, new WorkArea(0, 0, 1920, 1040, 1.0), new Point2D(960, 520), zoomedOut);

        Assert.True(zoomedLayout.Last().Center.DistanceTo(new Point2D(960, 520)) > normalLayout.Last().Center.DistanceTo(new Point2D(960, 520)));
        Assert.True(zoomedLayout[0].IconSize < normalLayout[0].IconSize);
    }
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter SpiralLayoutEngineTests`

Expected: FAIL because the spiral geometry types do not exist.

- [ ] **Step 3: Implement deterministic center-origin spiral layout**

Implement these public contracts:

```csharp
namespace SpiralDesk.Core.Spiral;

public readonly record struct Point2D(double X, double Y)
{
    public double DistanceTo(Point2D other) => Math.Sqrt(Math.Pow(X - other.X, 2) + Math.Pow(Y - other.Y, 2));
}

public readonly record struct Rect2D(double Left, double Top, double Width, double Height)
{
    public double Right => Left + Width;
    public double Bottom => Top + Height;
}

public sealed record WorkArea(double Left, double Top, double Width, double Height, double DpiScale);

public sealed record SpiralLayoutItem(string StableId, double Weight);

public sealed record SpiralLayoutOptions(double Zoom, double IconSize, double MinimumHitSize, double TurnSpacing, double AngleStepRadians)
{
    public static SpiralLayoutOptions Default { get; } = new(1.0, 48.0, 44.0, 74.0, 0.58);
}

public sealed record SpiralNode(string StableId, Point2D Center, double IconSize, Rect2D HitBounds, int ZIndex, double AngleRadians, double Radius);
```

`SpiralLayoutEngine.Arrange` calculates points on an Archimedean spiral using the organizer center as origin. Compute an inward bias vector from available edge distances, clamp every hit rectangle into the work area, and increase radius until no hit bounds overlap the previous two rings. Clamp `Zoom` to `0.55..1.45` and `IconSize` to at least `MinimumHitSize`.

- [ ] **Step 4: Run layout tests**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter SpiralLayoutEngineTests`

Expected: PASS with the three geometry tests.

- [ ] **Step 5: Commit layout geometry**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/Display SpiralDesk/src/SpiralDesk.Core/Spiral SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral
git commit -m "feat: calculate center-origin spiral layout"
```

### Task 2: Add Ordering, Search and Zoom State

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Core/Spiral/DesktopItemSorter.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Spiral/SpiralSearchIndex.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Spiral/SpiralInteractionState.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral/DesktopItemSorterTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral/SpiralSearchIndexTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral/SpiralInteractionStateTests.cs`

- [ ] **Step 1: Write failing behavior tests**

```csharp
[Fact]
public void Sort_InsertsNewItemsAtKindTailWithoutChangingManualOrder()
{
    var items = new[]
    {
        TestItem("folder", DesktopItemKind.Folder),
        TestItem("shortcut", DesktopItemKind.Shortcut),
        TestItem("doc", DesktopItemKind.Document),
        TestItem("new-doc", DesktopItemKind.Document)
    };
    var manual = new[] { "doc", "folder", "shortcut" };

    var sorted = DesktopItemSorter.Sort(items, manual).Select(x => x.Id.Value).ToArray();

    Assert.Equal(new[] { "doc", "new-doc", "folder", "shortcut" }, sorted);
}

[Fact]
public void Search_MatchesNameExtensionAndShortcutDisplayName()
{
    var index = new SpiralSearchIndex(new[] { TestItem("report", DesktopItemKind.Document, "Quarter Report.pdf") });
    var result = index.Search("pdf");
    Assert.Equal("report", Assert.Single(result.Matches).Id.Value);
}

[Fact]
public void WheelZoom_ClampsToReliableClickableRange()
{
    var state = SpiralInteractionState.Default;
    for (var i = 0; i < 40; i++) state = state.ApplyWheelDelta(-120);
    Assert.InRange(state.Zoom, 0.55, 1.45);
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter "DesktopItemSorterTests|SpiralSearchIndexTests|SpiralInteractionStateTests"`

Expected: FAIL because the ordering, search and interaction state types do not exist.

- [ ] **Step 3: Implement ordering, search and zoom state**

`DesktopItemSorter.Sort` uses this default kind order: `Folder`, `Shortcut`, `Document`, `Image`, `Other`, `System`. Manual order wins for known ids. Unknown items are inserted after the last manually ordered item of the same kind; if no same-kind item exists, insert at that kind's tail.

`SpiralSearchIndex.Search` normalizes with `StringComparer.CurrentCultureIgnoreCase`, matches display name, extension without dot, and parsing name, and returns matched items first while preserving stable sort order.

`SpiralInteractionState` contains `IsExpanded`, `IsLockedOpen`, `SearchText`, `Zoom`, `LastInputUtc`, and methods `ExpandFromHover`, `ToggleLock`, `CollapseFromLeave`, `ApplyTextInput`, `ApplyEscape`, and `ApplyWheelDelta`.

- [ ] **Step 4: Run all spiral Core tests**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter Spiral`

Expected: PASS for layout, ordering, search and interaction state tests.

- [ ] **Step 5: Commit spiral state**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/Spiral SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral
git commit -m "feat: manage spiral ordering search and zoom state"
```

### Task 3: Add Shell Icons and Native Item Actions

**Files:**
- Modify: `SpiralDesk/src/SpiralDesk.Windows/NativeMethods.txt`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Shell/ShellIconCache.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Shell/ShellItemActions.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Shell/DesktopShortcutCreator.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Shell/ShellIconCacheTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Shell/DesktopShortcutCreatorTests.cs`

- [ ] **Step 1: Write failing adapter tests with fake Shell ports**

```csharp
[Fact]
public async Task IconCache_KeysByItemDpiThemeAndModifiedStamp()
{
    var extractor = new RecordingIconExtractor();
    var cache = new ShellIconCache(extractor, capacity: 8);
    var item = IconRequest.ForFile(@"C:\Temp\a.txt", dpi: 1.0, theme: "light", modifiedUtcTicks: 100);

    await cache.GetOrLoadAsync(item, CancellationToken.None);
    await cache.GetOrLoadAsync(item, CancellationToken.None);

    Assert.Equal(1, extractor.CallCount);
}

[Fact]
public async Task ShortcutCreator_DropsExternalFileAsDesktopShortcut()
{
    using var desktop = new TemporaryDesktopFolders();
    var creator = new DesktopShortcutCreator(new FakeShortcutWriter());
    var result = await creator.CreateShortcutOnDesktopAsync(@"D:\Tools\App.exe", desktop.User, CancellationToken.None);

    Assert.Equal(Path.Combine(desktop.User, "App.lnk"), result.ShortcutPath);
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Windows.Tests --filter "ShellIconCacheTests|DesktopShortcutCreatorTests"`

Expected: FAIL because Shell icon and shortcut adapters do not exist.

- [ ] **Step 3: Implement Shell icon cache and native actions**

Append these functions and COM interfaces to `NativeMethods.txt`: `SHGetFileInfo`, `SHParseDisplayName`, `ShellExecuteEx`, `IShellItem`, `IContextMenu`, `IFileOperation`, `IShellLinkW`, `IPersistFile`.

`ShellIconCache` stores `IRandomAccessStreamReference` or file-backed PNG bytes keyed by stable item id, DPI scale, theme name and modified timestamp. Limit entries with an LRU list; when capacity is exceeded, dispose evicted image streams.

`ShellItemActions` exposes `OpenAsync`, `ShowContextMenuAsync`, `RenameAsync`, `DeleteToRecycleBinAsync`, `ShowPropertiesAsync`, and `OpenContainingFolderAsync`. Each method resolves the item through Shell parsing names and uses Shell APIs instead of direct file mutation.

`DesktopShortcutCreator.CreateShortcutOnDesktopAsync` creates a `.lnk` on the user desktop for external drops. If the target already exists, generate `Name (2).lnk`, `Name (3).lnk`, up to `Name (99).lnk`, then return a typed `ShortcutNameUnavailableException`.

- [ ] **Step 4: Run Windows Shell tests**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Windows.Tests --filter Shell`

Expected: PASS for fake-port tests. Real Shell context-menu smoke tests remain manual because they require visible UI.

- [ ] **Step 5: Commit Shell actions**

```powershell
git add SpiralDesk/src/SpiralDesk.Windows/NativeMethods.txt SpiralDesk/src/SpiralDesk.Windows/Shell SpiralDesk/tests/SpiralDesk.Windows.Tests/Shell
git commit -m "feat: bridge spiral items to native Shell actions"
```

### Task 4: Build the Transparent Spiral Window and Hit Testing

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralWindow.xaml`
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralWindow.xaml.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralHitTestMap.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralWindowPresenter.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral/SpiralHitTestMapTests.cs`

- [ ] **Step 1: Write failing hit-test tests**

```csharp
[Fact]
public void HitTest_WhenCollapsed_OnlyCenterReceivesInput()
{
    var map = SpiralHitTestMap.Collapsed(new Rect2D(100, 100, 56, 56));
    Assert.True(map.HitTest(new Point2D(128, 128)));
    Assert.False(map.HitTest(new Point2D(300, 300)));
}

[Fact]
public void HitTest_WhenExpanded_IncludesCenterItemsAndLabels()
{
    var map = SpiralHitTestMap.Expanded(
        new Rect2D(100, 100, 56, 56),
        new[] { new Rect2D(200, 200, 64, 64), new Rect2D(260, 200, 140, 26) });

    Assert.True(map.HitTest(new Point2D(225, 225)));
    Assert.True(map.HitTest(new Point2D(300, 210)));
    Assert.False(map.HitTest(new Point2D(30, 30)));
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter SpiralHitTestMapTests`

Expected: FAIL because `SpiralHitTestMap` does not exist.

- [ ] **Step 3: Implement transparent window input boundaries**

`SpiralWindow` is borderless, transparent, topmost, hidden from the taskbar and sized to the active monitor work area. `SpiralWindowPresenter` sets Win32 extended styles so transparent regions click through. `SpiralHitTestMap` returns native hit-test regions for only the center, visible icon hit bounds, labels, inline rename editor and open menu areas.

- [ ] **Step 4: Manual click-through smoke test**

Run: `dotnet run --project SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`

Expected: the center accepts drag/click; empty transparent pixels behind the window still click desktop or the app underneath.

- [ ] **Step 5: Commit transparent hit testing**

```powershell
git add SpiralDesk/src/SpiralDesk.App/Spiral SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral
git commit -m "feat: host spiral organizer in a transparent window"
```

### Task 5: Render Smooth Spiral Expansion with Composition and Win2D

**Files:**
- Modify: `SpiralDesk/Directory.Packages.props`
- Modify: `SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralRenderer.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralAnimationController.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/AcrylicPalette.cs`

- [ ] **Step 1: Add Win2D package references**

Add to `Directory.Packages.props`:

```xml
<PackageVersion Include="Win2D.WinUI" Version="1.4.0" />
```

Add to `SpiralDesk.App.csproj`:

```xml
<PackageReference Include="Win2D.WinUI" />
```

- [ ] **Step 2: Implement renderer resource creation**

`SpiralRenderer` owns a `Compositor`, root `ContainerVisual`, one center visual, one orbit-line visual and a pooled visual per visible item. `AcrylicPalette` samples Windows theme and wallpaper luminance inputs exposed by `DisplayCoordinator`; output fields are `GlassTint`, `StrokeColor`, `ShadowColor`, `LabelForeground`, and `AccentColors`.

- [ ] **Step 3: Implement spiral animation curves**

`SpiralAnimationController` exposes:

```csharp
public void AnimateExpand(IReadOnlyList<SpiralNode> nodes, TimeSpan duration);
public void AnimateCollapse(TimeSpan duration);
public void AnimateZoom(IReadOnlyList<SpiralNode> nodes, double zoom, TimeSpan duration);
public void PulseCenter(TimeSpan duration);
public void ApplyReducedMotion(bool enabled);
```

Expansion animates each item from the organizer center along its spiral angle using staggered offsets of `8 ms`, cubic easing, scale `0.72 -> 1.0`, and opacity `0 -> 1`. Collapse reverses to the center. Reduced motion keeps opacity and short radial movement only.

- [ ] **Step 4: Run animation smoke and performance check**

Run: `dotnet build SpiralDesk/SpiralDesk.sln -c Debug`

Expected: build exits `0`. Launch the app with a fake 80-item source, hover for `200 ms`, verify items visibly expand from the organizer center in a spiral, use the wheel to zoom, and confirm Task Manager does not show sustained CPU spikes after idle.

- [ ] **Step 5: Commit spiral rendering**

```powershell
git add SpiralDesk/Directory.Packages.props SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj SpiralDesk/src/SpiralDesk.App/Spiral
git commit -m "feat: render smooth spiral organizer animations"
```

### Task 6: Wire Hover, Lock, Search, Wheel and New-Item Pulse

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralInputController.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Spiral/SpiralViewModel.cs`
- Modify: `SpiralDesk/src/SpiralDesk.App/Lifecycle/AppStartupCoordinator.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral/SpiralInputTimingTests.cs`

- [ ] **Step 1: Write failing timing tests**

```csharp
[Fact]
public void Hover_DoesNotExpandBeforeTwoHundredMilliseconds()
{
    var clock = new FakeClock();
    var controller = new SpiralInputTiming(TimeSpan.FromMilliseconds(200), TimeSpan.FromMilliseconds(400), clock);
    controller.PointerEntered();
    clock.Advance(TimeSpan.FromMilliseconds(199));
    Assert.False(controller.ShouldExpand);
}

[Fact]
public void Leave_CollapsesAfterFourHundredMillisecondsUnlessLocked()
{
    var clock = new FakeClock();
    var controller = new SpiralInputTiming(TimeSpan.FromMilliseconds(200), TimeSpan.FromMilliseconds(400), clock);
    controller.PointerEntered();
    clock.Advance(TimeSpan.FromMilliseconds(200));
    controller.ToggleLock();
    controller.PointerExited();
    clock.Advance(TimeSpan.FromMilliseconds(500));
    Assert.False(controller.ShouldCollapse);
}
```

- [ ] **Step 2: Run the timing tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter SpiralInputTimingTests`

Expected: FAIL because input timing types do not exist.

- [ ] **Step 3: Implement interactive behavior**

`SpiralInputController` maps pointer enter to delayed expand at `200 ms`, pointer leave to delayed collapse at `400 ms`, center click to lock/unlock, `Esc` to clear search before collapse, wheel delta to `SpiralInteractionState.ApplyWheelDelta`, and text input to `SpiralSearchIndex.Search`. `SpiralViewModel` subscribes to `DesktopIndex` updates; when an Added or Reset snapshot contains a new stable id, call `SpiralAnimationController.PulseCenter`.

- [ ] **Step 4: Manual interaction verification**

Run: `dotnet run --project SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`

Expected: hover expands after about `200 ms`; leaving collapses after about `400 ms`; click locks; wheel zoom keeps the center fixed; typing filters without focusing a search box; new desktop files appear in the spiral and pulse the center.

- [ ] **Step 5: Commit spiral interactions**

```powershell
git add SpiralDesk/src/SpiralDesk.App/Spiral SpiralDesk/src/SpiralDesk.App/Lifecycle SpiralDesk/tests/SpiralDesk.Core.Tests/Spiral
git commit -m "feat: wire spiral hover search and zoom interactions"
```

### Task 7: Add Display, DPI and Virtual Desktop Continuity

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Windows/Display/DisplayCoordinator.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Display/VirtualDesktopBridge.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Display/SavedPlacement.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Display/SavedPlacementTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Display/DisplayCoordinatorTests.cs`

- [ ] **Step 1: Write failing placement tests**

```csharp
[Fact]
public void Restore_WhenSavedDisplayIsMissing_UsesPrimarySafeArea()
{
    var saved = new SavedPlacement("missing", 0.95, 0.95);
    var displays = new[]
    {
        new DisplayInfo("primary", true, new WorkArea(0, 0, 1920, 1040, 1.25))
    };

    var restored = saved.Resolve(displays, new Size2D(56, 56));

    Assert.Equal("primary", restored.DisplayId);
    Assert.InRange(restored.PixelX, 0, 1864);
    Assert.InRange(restored.PixelY, 0, 984);
}
```

- [ ] **Step 2: Run the placement tests and verify they fail**

Run: `dotnet test SpiralDesk/tests/SpiralDesk.Core.Tests --filter SavedPlacementTests`

Expected: FAIL because display placement contracts do not exist.

- [ ] **Step 3: Implement placement and display adapters**

`SavedPlacement` stores display id plus normalized `0..1` coordinates. `Resolve` clamps to the target work area, returns to primary when the display is unavailable, and keeps the whole organizer visible after taskbar, resolution or DPI changes.

`DisplayCoordinator` listens for `WM_DISPLAYCHANGE`, `WM_DPICHANGED`, `WM_SETTINGCHANGE` and work-area changes. `VirtualDesktopBridge` listens for virtual desktop changes and reattaches the single interactive visual host to the active desktop while preserving the same `SpiralInteractionState`.

- [ ] **Step 4: Manual dual-monitor verification**

Run: `dotnet run --project SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`

Expected: dragging the center to either monitor persists its normalized location; unplugging or disabling that monitor moves the center into the primary safe area; virtual desktop switching keeps one organizer instance visible.

- [ ] **Step 5: Commit display continuity**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/Display SpiralDesk/src/SpiralDesk.Windows/Display SpiralDesk/tests/SpiralDesk.Core.Tests/Display SpiralDesk/tests/SpiralDesk.Windows.Tests/Display
git commit -m "feat: keep spiral organizer visible across displays"
```

## Phase Exit Check

Run:

```powershell
dotnet test SpiralDesk/SpiralDesk.sln -c Release
dotnet build SpiralDesk/SpiralDesk.sln -c Release
git status --short
```

Expected: all automated tests PASS, build exits `0`, and the worktree is clean. Manual acceptance for this phase requires 30 and 80 desktop items, hover expand, lock, search, wheel zoom, native open, native context menu, new-item pulse, dual-monitor movement and virtual desktop switching.
