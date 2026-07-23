# Ti Strain Platform Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a parameterized SolidWorks Ti strain-platform part from the cited geometry, preserving the user's existing central-neck sketch.

**Architecture:** The existing `Ti bridge.SLDPRT` supplies the planar platform profile. It will be dimensioned and extruded into a 0.20 mm titanium part, then checked against the published 17 mm by 8 mm envelope, 12 mm mounting-hole pitch, and 0.50 mm neck width. Clamp hardware is deferred to a separate recommended-dimension assembly after the platform is valid.

**Tech Stack:** SolidWorks 2020; existing part document `Ti bridge.SLDPRT`.

---

### Task 1: Validate and finish the Ti platform profile

**Files:**
- Modify: open SolidWorks document `Ti bridge.SLDPRT`
- Reference: `D:/Program Files/Desktop/083902_1_online.pdf`, Fig. 2(a)

- [ ] **Step 1: Preserve the existing neck arcs and add the published dimensional constraints**

  Constrain the symmetric profile to an overall length of `17 mm`, overall width of `8 mm`, central neck width of `0.50 mm`, and `12 mm` mounting-hole center-to-center pitch. Keep the existing central arcs as the user-drawn basis.

- [ ] **Step 2: Add the two mounting holes**

  Create two through holes centered symmetrically on the long axis with a `12 mm` pitch. Use a provisional `2.20 mm` clearance diameter for the recommended M2 clamp screws; mark this feature as recommended, because the paper does not state the hole diameter.

- [ ] **Step 3: Verify the sketch**

  Confirm the profile is closed, symmetric about both centerlines, and contains no unintended construction geometry in the solid contour.

### Task 2: Create and verify the Ti solid

**Files:**
- Modify: open SolidWorks document `Ti bridge.SLDPRT`

- [ ] **Step 1: Extrude the platform**

  Use a blind boss extrusion of `0.20 mm`, the published platform thickness.

- [ ] **Step 2: Inspect the finished solid**

  Confirm the part is a single thin solid with two through mounting holes and a centered 0.50 mm neck.

- [ ] **Step 3: Save the part**

  Save the modified `Ti bridge.SLDPRT` in its current user-selected location without changing the file name.

### Task 3: Prepare the clamp assembly scope

**Files:**
- Create: SolidWorks assembly after Task 2 is visually approved

- [ ] **Step 1: Stop after the platform verification**

  Do not create clamp blocks until the user has inspected the completed Ti platform. The clamp geometry is not fully specified in the cited paper and must be visibly distinguished from the literature-derived Ti platform.

