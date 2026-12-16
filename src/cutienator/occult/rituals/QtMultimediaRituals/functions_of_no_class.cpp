//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtMultimedia: one ritual for each form.
#include <QtMultimedia/qaudio.h>

//  float QtAudio::convertVolume(float volume, VolumeScale from, VolumeScale
//      to)
extern "C" Q_DECL_EXPORT
float ritual_cute_convert_volume(float volume, int from, int to) {
  return QtAudio::convertVolume(
      volume, static_cast<QtAudio::VolumeScale>(from),
      static_cast<QtAudio::VolumeScale>(to));
}
