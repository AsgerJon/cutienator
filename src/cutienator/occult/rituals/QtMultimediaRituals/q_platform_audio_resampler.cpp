//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformaudioresampler_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformaudioresampler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qaudiobuffer.h>
#include <cstring>

//  A QPlatformAudioResampler that Python can take functions over in. Every QPlatformAudioResampler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QAudioBuffer * (*CuteQPlatformAudioResamplerCall0)(const void *, const char *, size_t, int *);
class CuteQPlatformAudioResampler : public QPlatformAudioResampler {
public:
  using QPlatformAudioResampler::QPlatformAudioResampler;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN23QPlatformAudioResampler8resampleEPKcm")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QAudioBuffer QPlatformAudioResampler::resample(const char *data,
  //      size_t size)
  QAudioBuffer resample(const char *data, size_t size) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformAudioResamplerCall0 cuteCall = reinterpret_cast<CuteQPlatformAudioResamplerCall0>(taken[0]);
      const QAudioBuffer * cuteGiven = cuteCall(this, data, size, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAudioBuffer();
  }
};

//  QPlatformAudioResampler::~QPlatformAudioResampler()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPlatformAudioResamplerD1Ev(QPlatformAudioResampler *self) {
  delete self;
}

//  QAudioBuffer QPlatformAudioResampler::resample(const char *data, size_t
//      size)
extern "C" Q_DECL_EXPORT
QAudioBuffer *ritual_ZN23QPlatformAudioResampler8resampleEPKcm(
    QPlatformAudioResampler *self,
    const char *data,
    size_t size) {
  return new QAudioBuffer(self->resample(data, size));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QPlatformAudioResampler::QPlatformAudioResampler()
extern "C" Q_DECL_EXPORT
QPlatformAudioResampler *ritual_ZN23QPlatformAudioResamplerC1Ev() {
  return new CuteQPlatformAudioResampler();
}

//  a Python function taken by a CuteQPlatformAudioResampler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformAudioResampler(
    QPlatformAudioResampler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformAudioResampler *>(self)->take(key, call);
}

//  the QMetaType of QPlatformAudioResampler, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformAudioResampler() {
  return new QMetaType(QMetaType::fromType<QPlatformAudioResampler>());
}
