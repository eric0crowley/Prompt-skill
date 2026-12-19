package com.lumi.compress;

import static org.junit.Assert.*;
import org.junit.Test;

public class DurationValidationTest {
  @Test public void shortClipsRejectNearlyEmptyAndInflatedOutputs() {
    assertFalse(CompressionPolicy.durationValid(1_000, 100));
    assertFalse(CompressionPolicy.durationValid(1_000, 3_500));
  }
  @Test public void smallTimingDifferencesRemainAcceptable() {
    assertTrue(CompressionPolicy.durationValid(1_000, 950));
    assertTrue(CompressionPolicy.durationValid(60_000, 59_000));
    assertTrue(CompressionPolicy.durationValid(100, 90));
  }
  @Test public void veryShortTruncationAndLongDiscrepancyAreRejected() {
    assertFalse(CompressionPolicy.durationValid(100, 1));
    assertFalse(CompressionPolicy.durationValid(600_000, 590_000));
    assertFalse(CompressionPolicy.durationValid(1_000, 0));
  }
  @Test public void unknownSourceDurationPreservesExistingBehavior() {
    assertTrue(CompressionPolicy.durationValid(0, 1_000));
  }
}
