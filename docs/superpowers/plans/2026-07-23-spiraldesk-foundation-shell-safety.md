# SpiralDesk Foundation and Shell Safety Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a runnable Windows 11 foundation that can enumerate desktop items, monitor changes, hide Explorer desktop icons only after the UI is ready, and restore the user's original icon visibility after normal or abnormal exit.

**Architecture:** A small WinUI 3 host depends on domain ports rather than Win32 directly. Windows-specific adapters live in `SpiralDesk.Windows`, persistent state lives in versioned JSON files, and an independent `SpiralDesk.RecoveryGuard` process owns crash restoration. This phase deliberately uses a plain placeholder hub so Shell safety can be proven before visual work begins.

**Tech Stack:** .NET 8, C# 12, WinUI 3, Windows App SDK `1.8.260710003`, CsWin32 `0.3.298`, xUnit `2.9.3`, Windows 11 SDK `10.0.26100.8249`

---

## File Map

- `SpiralDesk/SpiralDesk.sln`: solution entry point.
- `SpiralDesk/Directory.Build.props`: shared compiler, target framework, analyzer and warning settings.
- `SpiralDesk/Directory.Packages.props`: centrally pinned NuGet versions.
- `SpiralDesk/src/SpiralDesk.Core/`: platform-independent models, ports, recovery state machine and ordering logic.
- `SpiralDesk/src/SpiralDesk.Windows/`: Windows Shell enumeration, desktop visibility and file change adapters.
- `SpiralDesk/src/SpiralDesk.App/`: WinUI host, placeholder hub, tray lifecycle and startup coordination.
- `SpiralDesk/src/SpiralDesk.RecoveryGuard/`: watchdog executable that restores Explorer visibility.
- `SpiralDesk/tests/SpiralDesk.Core.Tests/`: fast domain tests.
- `SpiralDesk/tests/SpiralDesk.Windows.Tests/`: Windows adapter tests using temporary folders and guarded integration tests.

### Task 1: Install and Verify the Windows Build Toolchain

**Files:**
- Create: `SpiralDesk/global.json`
- Create: `SpiralDesk/scripts/verify-toolchain.ps1`

- [ ] **Step 1: Install the .NET 8 SDK**

Run in an elevated PowerShell window:

```powershell
winget install --id Microsoft.DotNet.SDK.8 --exact --accept-package-agreements --accept-source-agreements
```

Expected: `Successfully installed` and `dotnet --list-sdks` contains an `8.0.x` SDK.

- [ ] **Step 2: Install Visual Studio Build Tools with Windows App SDK components**

Run in an elevated PowerShell window:

```powershell
winget install --id Microsoft.VisualStudio.2022.BuildTools --exact --accept-package-agreements --accept-source-agreements --override "--wait --passive --add Microsoft.VisualStudio.Workload.ManagedDesktopBuildTools --add Microsoft.VisualStudio.ComponentGroup.WindowsAppSDK.Cs --add Microsoft.VisualStudio.Component.Windows11SDK.26100 --includeRecommended"
```

Expected: Visual Studio Installer reports the three requested components as installed.

- [ ] **Step 3: Pin the SDK and add a deterministic toolchain check**

Create `SpiralDesk/global.json`:

```json
{
  "sdk": {
    "version": "8.0.100",
    "rollForward": "latestFeature"
  }
}
```

Create `SpiralDesk/scripts/verify-toolchain.ps1`:

```powershell
$ErrorActionPreference = 'Stop'

$sdk = dotnet --version
if ($sdk -notmatch '^8\.') {
    throw "Expected .NET 8 SDK, found '$sdk'."
}

$vswhere = Join-Path ${env:ProgramFiles(x86)} 'Microsoft Visual Studio\Installer\vswhere.exe'
if (-not (Test-Path -LiteralPath $vswhere)) {
    throw 'Visual Studio Installer discovery tool was not found.'
}

$install = & $vswhere -latest -products * -requires Microsoft.VisualStudio.ComponentGroup.WindowsAppSDK.Cs -property installationPath
if ([string]::IsNullOrWhiteSpace($install)) {
    throw 'Windows App SDK C# build tools are not installed.'
}

Write-Output "dotnet=$sdk"
Write-Output "visualStudio=$install"
```

- [ ] **Step 4: Run the toolchain check**

Run: `powershell -ExecutionPolicy Bypass -File SpiralDesk/scripts/verify-toolchain.ps1`

Expected: exit code `0`, one `dotnet=8.x` line and one `visualStudio=C:\Program Files\Microsoft Visual Studio\2022\BuildTools` line or the machine-specific Visual Studio installation path.

- [ ] **Step 5: Commit the prerequisite scripts**

```powershell
git add SpiralDesk/global.json SpiralDesk/scripts/verify-toolchain.ps1
git commit -m "build: verify SpiralDesk Windows toolchain"
```

### Task 2: Scaffold the Solution and Pin Dependencies

**Files:**
- Create: `SpiralDesk/SpiralDesk.sln`
- Create: `SpiralDesk/Directory.Build.props`
- Create: `SpiralDesk/Directory.Packages.props`
- Create: `SpiralDesk/src/SpiralDesk.Core/SpiralDesk.Core.csproj`
- Create: `SpiralDesk/src/SpiralDesk.Windows/SpiralDesk.Windows.csproj`
- Create: `SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`
- Create: `SpiralDesk/src/SpiralDesk.RecoveryGuard/SpiralDesk.RecoveryGuard.csproj`
- Create: `SpiralDesk/tests/SpiralDesk.Core.Tests/SpiralDesk.Core.Tests.csproj`
- Create: `SpiralDesk/tests/SpiralDesk.Windows.Tests/SpiralDesk.Windows.Tests.csproj`

- [ ] **Step 1: Create projects with the CLI**

Run from `SpiralDesk/`:

```powershell
dotnet new sln -n SpiralDesk
dotnet new classlib -n SpiralDesk.Core -o src/SpiralDesk.Core -f net8.0
dotnet new classlib -n SpiralDesk.Windows -o src/SpiralDesk.Windows -f net8.0-windows10.0.22621.0
dotnet new console -n SpiralDesk.RecoveryGuard -o src/SpiralDesk.RecoveryGuard -f net8.0-windows10.0.22621.0
dotnet new xunit -n SpiralDesk.Core.Tests -o tests/SpiralDesk.Core.Tests -f net8.0
dotnet new xunit -n SpiralDesk.Windows.Tests -o tests/SpiralDesk.Windows.Tests -f net8.0-windows10.0.22621.0
```

Expected: six project directories are created. `SpiralDesk.App` is added manually in Step 3 because the machine may not expose a WinUI CLI template.

- [ ] **Step 2: Add shared build and package settings**

Create `SpiralDesk/Directory.Build.props`:

```xml
<Project>
  <PropertyGroup>
    <LangVersion>12.0</LangVersion>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
    <AnalysisLevel>latest-recommended</AnalysisLevel>
    <TargetPlatformMinVersion>10.0.22621.0</TargetPlatformMinVersion>
  </PropertyGroup>
</Project>
```

Create `SpiralDesk/Directory.Packages.props`:

```xml
<Project>
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Microsoft.WindowsAppSDK" Version="1.8.260710003" />
    <PackageVersion Include="Microsoft.Windows.CsWin32" Version="0.3.298" />
    <PackageVersion Include="Microsoft.Windows.SDK.BuildTools" Version="10.0.26100.8249" />
    <PackageVersion Include="Microsoft.NET.Test.Sdk" Version="18.8.1" />
    <PackageVersion Include="xunit" Version="2.9.3" />
    <PackageVersion Include="xunit.runner.visualstudio" Version="3.1.5" />
    <PackageVersion Include="coverlet.collector" Version="10.0.1" />
  </ItemGroup>
</Project>
```

- [ ] **Step 3: Create the unpackaged WinUI application project**

Create `SpiralDesk/src/SpiralDesk.App/SpiralDesk.App.csproj`:

```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>WinExe</OutputType>
    <TargetFramework>net8.0-windows10.0.22621.0</TargetFramework>
    <UseWinUI>true</UseWinUI>
    <WindowsPackageType>None</WindowsPackageType>
    <WindowsAppSDKSelfContained>true</WindowsAppSDKSelfContained>
    <RuntimeIdentifiers>win-x64</RuntimeIdentifiers>
    <ApplicationManifest>app.manifest</ApplicationManifest>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.WindowsAppSDK" />
    <PackageReference Include="Microsoft.Windows.SDK.BuildTools" />
    <ProjectReference Include="..\SpiralDesk.Core\SpiralDesk.Core.csproj" />
    <ProjectReference Include="..\SpiralDesk.Windows\SpiralDesk.Windows.csproj" />
  </ItemGroup>
</Project>
```

Add this item group to `SpiralDesk/src/SpiralDesk.Windows/SpiralDesk.Windows.csproj`:

```xml
<ItemGroup>
  <PackageReference Include="Microsoft.Windows.CsWin32" PrivateAssets="all" />
  <ProjectReference Include="..\SpiralDesk.Core\SpiralDesk.Core.csproj" />
</ItemGroup>
```

Add this item group to `SpiralDesk/src/SpiralDesk.RecoveryGuard/SpiralDesk.RecoveryGuard.csproj`:

```xml
<ItemGroup>
  <ProjectReference Include="..\SpiralDesk.Core\SpiralDesk.Core.csproj" />
  <ProjectReference Include="..\SpiralDesk.Windows\SpiralDesk.Windows.csproj" />
</ItemGroup>
```

Add this item group to `SpiralDesk/tests/SpiralDesk.Core.Tests/SpiralDesk.Core.Tests.csproj`:

```xml
<ItemGroup>
  <PackageReference Include="Microsoft.NET.Test.Sdk" />
  <PackageReference Include="xunit" />
  <PackageReference Include="xunit.runner.visualstudio" />
  <PackageReference Include="coverlet.collector" />
  <ProjectReference Include="..\..\src\SpiralDesk.Core\SpiralDesk.Core.csproj" />
</ItemGroup>
```

Add this item group to `SpiralDesk/tests/SpiralDesk.Windows.Tests/SpiralDesk.Windows.Tests.csproj`:

```xml
<ItemGroup>
  <PackageReference Include="Microsoft.NET.Test.Sdk" />
  <PackageReference Include="xunit" />
  <PackageReference Include="xunit.runner.visualstudio" />
  <PackageReference Include="coverlet.collector" />
  <ProjectReference Include="..\..\src\SpiralDesk.Core\SpiralDesk.Core.csproj" />
  <ProjectReference Include="..\..\src\SpiralDesk.Windows\SpiralDesk.Windows.csproj" />
</ItemGroup>
```

- [ ] **Step 4: Add all projects to the solution and build**

```powershell
dotnet sln SpiralDesk.sln add src/SpiralDesk.Core/SpiralDesk.Core.csproj src/SpiralDesk.Windows/SpiralDesk.Windows.csproj src/SpiralDesk.App/SpiralDesk.App.csproj src/SpiralDesk.RecoveryGuard/SpiralDesk.RecoveryGuard.csproj tests/SpiralDesk.Core.Tests/SpiralDesk.Core.Tests.csproj tests/SpiralDesk.Windows.Tests/SpiralDesk.Windows.Tests.csproj
dotnet restore SpiralDesk.sln
dotnet build SpiralDesk.sln -c Debug
```

Expected: restore and build exit `0`; no warnings are emitted.

- [ ] **Step 5: Commit the solution scaffold**

```powershell
git add SpiralDesk/SpiralDesk.sln SpiralDesk/Directory.Build.props SpiralDesk/Directory.Packages.props SpiralDesk/src SpiralDesk/tests
git commit -m "build: scaffold SpiralDesk solution"
```

### Task 3: Define Desktop Item and Visibility Contracts

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Core/Desktop/DesktopItem.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Desktop/DesktopItemId.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Desktop/IDesktopItemSource.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Desktop/IDesktopVisibility.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Desktop/DesktopItemIdTests.cs`

- [ ] **Step 1: Write failing identity tests**

```csharp
public sealed class DesktopItemIdTests
{
    [Fact]
    public void ForPath_NormalizesCaseAndSeparators()
    {
        Assert.Equal(
            DesktopItemId.ForPath(@"C:\Users\ME\Desktop\Note.txt"),
            DesktopItemId.ForPath(@"c:/users/me/desktop/note.txt"));
    }

    [Fact]
    public void ForShellObject_UsesParsingName()
    {
        var id = DesktopItemId.ForShellObject("shell:::{645FF040-5081-101B-9F08-00AA002F954E}");
        Assert.Equal("shell:shell:::{645ff040-5081-101b-9f08-00aa002f954e}", id.Value);
    }
}
```

- [ ] **Step 2: Run the tests and verify the expected failure**

Run: `dotnet test tests/SpiralDesk.Core.Tests --filter DesktopItemIdTests`

Expected: FAIL because `DesktopItemId` does not exist.

- [ ] **Step 3: Implement the contracts**

```csharp
namespace SpiralDesk.Core.Desktop;

public readonly record struct DesktopItemId(string Value)
{
    public static DesktopItemId ForPath(string path)
    {
        var full = Path.GetFullPath(path).Replace('/', '\\').TrimEnd('\\').ToLowerInvariant();
        return new($"path:{full}");
    }

    public static DesktopItemId ForShellObject(string parsingName) =>
        new($"shell:{parsingName.Trim().ToLowerInvariant()}");
}

public enum DesktopItemKind { Folder, Shortcut, Document, Image, Other, System }

public sealed record DesktopItem(
    DesktopItemId Id,
    string DisplayName,
    string ParsingName,
    string? FileSystemPath,
    DesktopItemKind Kind,
    bool IsPublicDesktop);

public interface IDesktopItemSource
{
    Task<IReadOnlyList<DesktopItem>> GetSnapshotAsync(CancellationToken cancellationToken);
    IAsyncEnumerable<DesktopChange> WatchAsync(CancellationToken cancellationToken);
}

public enum DesktopChangeKind { Added, Updated, Removed, Reset }
public sealed record DesktopChange(DesktopChangeKind Kind, DesktopItemId? ItemId);

public interface IDesktopVisibility
{
    Task<bool> GetIconsVisibleAsync(CancellationToken cancellationToken);
    Task SetIconsVisibleAsync(bool visible, CancellationToken cancellationToken);
}
```

- [ ] **Step 4: Run all Core tests**

Run: `dotnet test tests/SpiralDesk.Core.Tests`

Expected: PASS with `2` identity tests.

- [ ] **Step 5: Commit the domain contracts**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/Desktop SpiralDesk/tests/SpiralDesk.Core.Tests/Desktop
git commit -m "feat: define desktop item contracts"
```

### Task 4: Implement Versioned Atomic State Storage

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Core/State/AppState.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/State/IStateStore.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/State/JsonStateStore.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/State/JsonStateStoreTests.cs`

- [ ] **Step 1: Write failing round-trip and corruption tests**

```csharp
public sealed class JsonStateStoreTests : IDisposable
{
    private readonly string _root = Path.Combine(Path.GetTempPath(), $"SpiralDesk-{Guid.NewGuid():N}");

    [Fact]
    public async Task SaveThenLoad_RoundTripsVersionedState()
    {
        var store = new JsonStateStore(_root);
        var state = AppState.Default with { SpiralZoom = 0.75 };
        await store.SaveAsync(state, CancellationToken.None);
        Assert.Equal(state, await store.LoadAsync(CancellationToken.None));
    }

    [Fact]
    public async Task Load_WhenJsonIsCorrupt_ReturnsDefaultAndPreservesBadFile()
    {
        Directory.CreateDirectory(_root);
        await File.WriteAllTextAsync(Path.Combine(_root, "layout.json"), "{broken");
        var loaded = await new JsonStateStore(_root).LoadAsync(CancellationToken.None);
        Assert.Equal(AppState.Default, loaded);
        Assert.Single(Directory.GetFiles(_root, "layout.corrupt-*.json"));
    }

    public void Dispose() { if (Directory.Exists(_root)) Directory.Delete(_root, true); }
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test tests/SpiralDesk.Core.Tests --filter JsonStateStoreTests`

Expected: FAIL because `JsonStateStore` and `AppState` do not exist.

- [ ] **Step 3: Implement atomic JSON storage**

Define `AppState` with `SchemaVersion`, `SpiralZoom`, normalized hub position, display id, manual item order and eight optional dock slots. In `JsonStateStore.SaveAsync`, serialize to `layout.json.tmp`, flush the stream, then call `File.Move(temp, target, true)`. In `LoadAsync`, deserialize with `JsonSerializerOptions(JsonSerializerDefaults.Web)`; on `JsonException`, move the bad file to `layout.corrupt-{UTC timestamp}.json` and return `AppState.Default`.

Core implementation shape:

```csharp
public sealed record AppState(
    int SchemaVersion,
    double SpiralZoom,
    double HubX,
    double HubY,
    string? DisplayId,
    IReadOnlyList<string> ItemOrder,
    IReadOnlyList<string?> DockSlots)
{
    public static AppState Default { get; } =
        new(1, 1.0, 0.5, 0.5, null, Array.Empty<string>(), Enumerable.Repeat<string?>(null, 8).ToArray());
}
```

- [ ] **Step 4: Run storage tests and inspect artifacts**

Run: `dotnet test tests/SpiralDesk.Core.Tests --filter JsonStateStoreTests`

Expected: PASS with `2` tests and no temporary directories left after test disposal.

- [ ] **Step 5: Commit state storage**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/State SpiralDesk/tests/SpiralDesk.Core.Tests/State
git commit -m "feat: persist SpiralDesk state atomically"
```

### Task 5: Implement Guarded Explorer Desktop Visibility

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Windows/NativeMethods.txt`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Desktop/ExplorerDesktopVisibility.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Desktop/DesktopWindowLocator.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Desktop/DesktopWindowLocatorTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Desktop/ExplorerDesktopVisibilityIntegrationTests.cs`

- [ ] **Step 1: Write a failing locator test around an injectable window tree**

```csharp
[Fact]
public void Locate_UsesWorkerWWhenProgmanHasNoDefView()
{
    var tree = FakeWindowTree.WorkerWDesktop(listViewVisible: true);
    var result = new DesktopWindowLocator(tree).Locate();
    Assert.Equal(tree.ListView, result.ListView);
}
```

- [ ] **Step 2: Run the locator test and verify it fails**

Run: `dotnet test tests/SpiralDesk.Windows.Tests --filter DesktopWindowLocatorTests`

Expected: FAIL because `DesktopWindowLocator` does not exist.

- [ ] **Step 3: Generate only the required Win32 functions and implement visibility**

Create `NativeMethods.txt`:

```text
FindWindow
FindWindowEx
EnumWindows
IsWindowVisible
ShowWindow
```

`DesktopWindowLocator` must first search `Progman -> SHELLDLL_DefView -> SysListView32`. If that fails, enumerate top-level `WorkerW` windows and select the one containing the same descendant chain. `ExplorerDesktopVisibility.GetIconsVisibleAsync` calls `IsWindowVisible` on the resolved list view. `SetIconsVisibleAsync` calls `ShowWindow(SW_SHOW)` or `ShowWindow(SW_HIDE)`, reacquires the window after Explorer restart, and verifies the resulting state before returning.

- [ ] **Step 4: Add an opt-in real desktop integration test**

```csharp
[Fact]
public async Task HideThenRestore_RestoresOriginalState()
{
    if (Environment.GetEnvironmentVariable("SPIRALDESK_RUN_DESKTOP_TESTS") != "1") return;
    var visibility = new ExplorerDesktopVisibility();
    var original = await visibility.GetIconsVisibleAsync(CancellationToken.None);
    try
    {
        await visibility.SetIconsVisibleAsync(!original, CancellationToken.None);
        Assert.Equal(!original, await visibility.GetIconsVisibleAsync(CancellationToken.None));
    }
    finally
    {
        await visibility.SetIconsVisibleAsync(original, CancellationToken.None);
    }
}
```

Run first without the environment variable: `dotnet test tests/SpiralDesk.Windows.Tests --filter ExplorerDesktopVisibilityIntegrationTests`

Expected: PASS without changing the real desktop. Run the opt-in test only after manually closing sensitive work: `$env:SPIRALDESK_RUN_DESKTOP_TESTS='1'; dotnet test tests/SpiralDesk.Windows.Tests --filter HideThenRestore_RestoresOriginalState`.

- [ ] **Step 5: Commit visibility support**

```powershell
git add SpiralDesk/src/SpiralDesk.Windows/NativeMethods.txt SpiralDesk/src/SpiralDesk.Windows/Desktop SpiralDesk/tests/SpiralDesk.Windows.Tests/Desktop
git commit -m "feat: control Explorer desktop icon visibility"
```

### Task 6: Build the Recovery Protocol and Watchdog

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Core/Recovery/RecoveryRecord.cs`
- Create: `SpiralDesk/src/SpiralDesk.Core/Recovery/RecoveryCoordinator.cs`
- Create: `SpiralDesk/src/SpiralDesk.RecoveryGuard/Program.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Recovery/RecoveryCoordinatorTests.cs`

- [ ] **Step 1: Write failing state-machine tests**

```csharp
[Fact]
public async Task ArmThenHide_RecordsOriginalStateBeforeChangingExplorer()
{
    var events = new List<string>();
    var visibility = new RecordingVisibility(events, original: false);
    var records = new RecordingRecoveryStore(events);
    var coordinator = new RecoveryCoordinator(visibility, records);

    await coordinator.ArmAndHideAsync(42, CancellationToken.None);

    Assert.Equal(new[] { "read-visibility", "write-armed:false", "hide", "write-hidden:false" }, events);
}

[Fact]
public async Task Restore_UsesOriginalHiddenStateInsteadOfAlwaysShowing()
{
    var visibility = new FakeVisibility(current: false);
    var coordinator = new RecoveryCoordinator(visibility, new FakeRecoveryStore(RecoveryRecord.Hidden(42, originalVisible: false)));
    await coordinator.RestoreAsync(CancellationToken.None);
    Assert.False(visibility.Current);
}
```

- [ ] **Step 2: Run the recovery tests and verify they fail**

Run: `dotnet test tests/SpiralDesk.Core.Tests --filter RecoveryCoordinatorTests`

Expected: FAIL because recovery types do not exist.

- [ ] **Step 3: Implement the recovery state machine**

Use states `Armed`, `IconsHidden`, and `Restored`. `ArmAndHideAsync` must persist process id and original visibility before calling `SetIconsVisibleAsync(false)`. `RestoreAsync` must be idempotent: it restores `OriginalIconsVisible`, writes `Restored`, and deletes `recovery.json` only after read-back confirms the expected Explorer state.

- [ ] **Step 4: Implement the independent guard executable**

`SpiralDesk.RecoveryGuard` accepts `--pid`, `--record`, and `--parent-start-utc`. It opens the process, verifies `StartTime` matches the supplied value to avoid PID reuse, waits for exit, loads `recovery.json`, and calls `RecoveryCoordinator.RestoreAsync`. Return codes are `0` restored or no work, `2` invalid arguments, and `3` restoration failed. Log failures to `%LocalAppData%\SpiralDesk\recovery.log` without including file names from the desktop.

Run: `dotnet test SpiralDesk.sln`

Expected: all Core and Windows tests PASS.

- [ ] **Step 5: Commit the recovery protocol**

```powershell
git add SpiralDesk/src/SpiralDesk.Core/Recovery SpiralDesk/src/SpiralDesk.RecoveryGuard SpiralDesk/tests/SpiralDesk.Core.Tests/Recovery
git commit -m "feat: restore desktop icons after abnormal exit"
```

### Task 7: Enumerate and Monitor Desktop Items

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.Windows/Desktop/FileSystemDesktopSource.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Desktop/KnownDesktopItemCatalog.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Desktop/CompositeDesktopItemSource.cs`
- Create: `SpiralDesk/src/SpiralDesk.Windows/Desktop/DesktopChangeDebouncer.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Desktop/FileSystemDesktopSourceTests.cs`
- Test: `SpiralDesk/tests/SpiralDesk.Windows.Tests/Desktop/CompositeDesktopItemSourceTests.cs`

- [ ] **Step 1: Write failing temporary-directory tests**

```csharp
[Fact]
public async Task Snapshot_MergesUserAndPublicDesktopWithoutDuplicates()
{
    using var folders = new TemporaryDesktopFolders();
    folders.WriteUser("notes.txt");
    folders.WritePublic("shared.lnk");
    var source = new FileSystemDesktopSource(folders.User, folders.Public);

    var items = await source.GetSnapshotAsync(CancellationToken.None);

    Assert.Collection(items.OrderBy(x => x.DisplayName),
        item => Assert.Equal("notes.txt", item.DisplayName),
        item => Assert.Equal("shared.lnk", item.DisplayName));
}

[Fact]
public async Task Watch_CoalescesCreateAndChangeIntoOneReset()
{
    using var folders = new TemporaryDesktopFolders();
    var source = new FileSystemDesktopSource(folders.User, folders.Public, TimeSpan.FromMilliseconds(50));
    using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(3));
    var changes = source.WatchAsync(timeout.Token).GetAsyncEnumerator(timeout.Token);
    folders.WriteUser("new.txt");
    Assert.True(await changes.MoveNextAsync());
    Assert.Equal(DesktopChangeKind.Reset, changes.Current.Kind);
}
```

- [ ] **Step 2: Run the tests and verify they fail**

Run: `dotnet test tests/SpiralDesk.Windows.Tests --filter FileSystemDesktopSourceTests`

Expected: FAIL because the file-system source does not exist.

- [ ] **Step 3: Implement file-system enumeration and debounced watchers**

Enumerate with `Directory.EnumerateFileSystemEntries`; classify `.lnk`, folders, image extensions and document extensions; use `FileSystemWatcher` for both directories; merge all watcher callbacks through a `Channel<DesktopChange>`; emit one `Reset` after `150 ms` of quiet time. Catch `IOException` and `UnauthorizedAccessException`, retry snapshot once after `250 ms`, then surface a typed `DesktopSourceUnavailableException`.

- [ ] **Step 4: Add enabled system desktop items**

`KnownDesktopItemCatalog` checks `HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\HideDesktopIcons\NewStartPanel` for these CLSIDs and includes values that are absent or `0`: This PC, Recycle Bin, Network, Control Panel and User Files. Each item uses parsing name `shell:::{CLSID}` and `DesktopItemKind.System`. `CompositeDesktopItemSource` merges file and system items by `DesktopItemId`.

Run: `dotnet test tests/SpiralDesk.Windows.Tests`

Expected: all Windows adapter tests PASS; real desktop tests remain opt-in.

- [ ] **Step 5: Commit desktop indexing**

```powershell
git add SpiralDesk/src/SpiralDesk.Windows/Desktop SpiralDesk/tests/SpiralDesk.Windows.Tests/Desktop
git commit -m "feat: index and monitor desktop items"
```

### Task 8: Wire a Minimal Safe WinUI Host

**Files:**
- Create: `SpiralDesk/src/SpiralDesk.App/App.xaml`
- Create: `SpiralDesk/src/SpiralDesk.App/App.xaml.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/HubWindow.xaml`
- Create: `SpiralDesk/src/SpiralDesk.App/HubWindow.xaml.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Lifecycle/AppStartupCoordinator.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/Lifecycle/TrayHost.cs`
- Create: `SpiralDesk/src/SpiralDesk.App/app.manifest`
- Test: `SpiralDesk/tests/SpiralDesk.Core.Tests/Recovery/AppStartupCoordinatorTests.cs`

- [ ] **Step 1: Write a failing startup ordering test**

```csharp
[Fact]
public async Task Start_HidesIconsOnlyAfterHubReportsReady()
{
    var events = new List<string>();
    var coordinator = StartupCoordinatorFixture.Create(events);
    await coordinator.StartAsync(CancellationToken.None);
    Assert.Equal(new[] { "restore-stale", "start-guard", "show-hub", "hub-ready", "hide-icons", "start-watch" }, events);
}
```

- [ ] **Step 2: Run the test and verify it fails**

Run: `dotnet test tests/SpiralDesk.Core.Tests --filter AppStartupCoordinatorTests`

Expected: FAIL because the startup coordinator is not implemented.

- [ ] **Step 3: Implement the minimal host and lifecycle order**

`HubWindow` is a `56×56` borderless window containing a single acrylic-styled button and an automation name of `SpiralDesk 收纳中心`. `AppStartupCoordinator` performs exactly this order: restore stale recovery record; start guard; create and show hub; await first composition frame; arm and hide icons; start item watchers. If any step before hiding fails, leave Explorer unchanged. If any later step fails, invoke restoration before showing an error dialog.

- [ ] **Step 4: Add tray recovery commands and run guarded smoke tests**

Tray menu commands are `展开/收起` (disabled in this phase), `设置` (disabled), `恢复桌面图标`, and `退出`. Both restore and exit call the idempotent recovery coordinator. Run:

```powershell
dotnet test SpiralDesk/SpiralDesk.sln
dotnet build SpiralDesk/SpiralDesk.sln -c Debug
```

Expected: all tests PASS and build exits `0`. Then run `SpiralDesk.App.exe`, verify the placeholder hub appears before icons hide, choose `恢复桌面图标`, and verify the original state returns.

- [ ] **Step 5: Commit the safe runnable foundation**

```powershell
git add SpiralDesk/src/SpiralDesk.App SpiralDesk/tests/SpiralDesk.Core.Tests/Recovery
git commit -m "feat: launch SpiralDesk with guarded icon hiding"
```

## Phase Exit Check

Run:

```powershell
dotnet test SpiralDesk/SpiralDesk.sln -c Release
dotnet build SpiralDesk/SpiralDesk.sln -c Release
git status --short
```

Expected: all tests PASS, build exits `0`, and the worktree is clean. Manually force-end `SpiralDesk.App.exe` once and verify `SpiralDesk.RecoveryGuard.exe` restores the exact icon visibility state that existed before startup. Do not begin the visual phase until this recovery exercise succeeds.
