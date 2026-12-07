//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qaudiodecoder_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/qaudiodecoder.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qaudiodecoder_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QAudioDecoderPrivate that Python can take functions over in. Every QAudioDecoderPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAudioDecoderPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAudioDecoderPrivate : public QAudioDecoderPrivate {
public:
  using QAudioDecoderPrivate::QAudioDecoderPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAudioDecoderPrivateCall0 cuteCall = reinterpret_cast<CuteQAudioDecoderPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAudioDecoder *QAudioDecoderPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAudioDecoder *ritual_ZN20QAudioDecoderPrivate6q_funcEv(
    QAudioDecoderPrivate *self) {
  return self->q_func();
}

//  const QAudioDecoder *QAudioDecoderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAudioDecoder *ritual_ZNK20QAudioDecoderPrivate6q_funcEv(
    const QAudioDecoderPrivate *self) {
  return self->q_func();
}

//  QAudioDecoderPrivate::~QAudioDecoderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAudioDecoderPrivateD1Ev(QAudioDecoderPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  reads the data member QUrl QAudioDecoderPrivate::unresolvedUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_20QAudioDecoderPrivate13unresolvedUrl(
    QAudioDecoderPrivate *self) {
  return &self->unresolvedUrl;
}

//  writes the data member QUrl QAudioDecoderPrivate::unresolvedUrl
extern "C" Q_DECL_EXPORT
void ritual_set_20QAudioDecoderPrivate13unresolvedUrl(
    QAudioDecoderPrivate *self,
    const QUrl *value) {
  self->unresolvedUrl = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQAudioDecoderPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAudioDecoderPrivate(
    QAudioDecoderPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAudioDecoderPrivate *>(self)->take(key, call);
}

//  the QMetaType of QAudioDecoderPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAudioDecoderPrivate() {
  return new QMetaType(QMetaType::fromType<QAudioDecoderPrivate>());
}
