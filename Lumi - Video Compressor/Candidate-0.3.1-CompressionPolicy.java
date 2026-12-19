package com.lumi.compress;

/** Starting estimates, not a perceptual-quality or file-size guarantee. */
final class CompressionPolicy {
  static final int BALANCED=0, QUALITY=1, TARGET=2;
  private CompressionPolicy() {}
  // Legacy default, used by tests and when frame-rate data is missing.
  static int videoBitrate(int width, int height, long videoBps, long totalBps, long audioBps) {
    long pixels=(long)Math.max(1,width)*Math.max(1,height);
    long ceiling=Math.max(800_000L,Math.min(8_000_000L,pixels > 4_000_000L ? 8_000_000L : pixels*2L));
    long source=videoBps;
    if(source<=0 && totalBps>0) source=Math.max(0,totalBps-Math.max(0,audioBps));
    if(source<=0) return (int)ceiling;
    return (int)Math.max(300_000L,Math.min(ceiling,Math.round(source*0.80)));
  }
  static int recommended(int width,int height,float fps,long videoBps,long totalBps,long audioBps,int mode){
    long pixels=(long)Math.max(1,width)*Math.max(1,height);
    double frameFactor=fps>0 ? Math.max(0.75,Math.min(2.0,fps/30.0)) : 1.0;
    double qualityFactor=mode==QUALITY ? 1.6 : 1.0;
    long ceiling=(long)Math.max(800_000,Math.min(16_000_000,pixels*2.0*frameFactor*qualityFactor));
    long source=videoBps>0?videoBps:(totalBps>0?Math.max(0,totalBps-Math.max(0,audioBps)):0);
    long estimate=source>0?Math.round(source*(mode==QUALITY?0.95:0.80)):ceiling;
    return (int)Math.max(300_000,Math.min(ceiling,estimate));
  }
  // Reserve 3% for container/estimation overhead; audio rate is an estimate.
  // Returning 0 means that even a very low video bitrate is impossible.
  static int targetBitrate(long targetBytes,long durationMs,long audioBps){
    if(targetBytes<=0||durationMs<=0)return 0;
    double total=(targetBytes*8.0*1000.0/durationMs)*0.97;
    double video=total-Math.max(0,audioBps);
    if(video<100_000)return 0;
    return (int)Math.min(16_000_000,video);
  }
  static int[] scaledDimensions(int width,int height,int maxShortSide){
    if(width<=0||height<=0)return new int[]{width,height};
    int shortest=Math.min(width,height);
    if(maxShortSide<=0||shortest<=maxShortSide)return new int[]{width,height};
    double factor=(double)maxShortSide/shortest;
    return new int[]{Math.max(2,((int)(width*factor))/2*2),Math.max(2,((int)(height*factor))/2*2)};
  }
  static boolean durationValid(long sourceMs,long outputMs) {
    if(outputMs<=0)return false;
    if(sourceMs<=0)return true;
    long diff=sourceMs>outputMs ? sourceMs-outputMs : outputMs-sourceMs;
    // Short clips must not accept multi-second discrepancies. This is only a
    // metadata sanity check; it cannot prove playability or A/V sync.
    long tolerance=Math.min(3000L,Math.max(50L,sourceMs/10));
    tolerance=Math.min(tolerance,Math.max(1L,sourceMs/2));
    return diff<=tolerance;
  }
  static boolean keepOriginal(long source, long output) { return source>0 && output>=source; }
  static int reduction(long source, long output) {
    if(source<=0 || output<0 || output>=source) return 0;
    return (int)Math.round(100.0*(source-output)/source);
  }
}
