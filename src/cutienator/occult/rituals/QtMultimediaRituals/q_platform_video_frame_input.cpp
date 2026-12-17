//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QPlatformVideoFrameInput in
//  QtMultimedia/private/qplatformvideoframeinput_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtMultimedia/qtmultimediaglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformvideoframeinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QPlatformVideoFrameInput::encoderUpdated()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_video_frame_input_encoder_updated(
    QPlatformVideoFrameInput *self) {
  self->encoderUpdated();
}
