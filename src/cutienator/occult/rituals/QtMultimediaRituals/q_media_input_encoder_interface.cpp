//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qmediainputencoderinterface_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qmediainputencoderinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QMediaInputEncoderInterface that Python can take functions over in. Every QMediaInputEncoderInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQMediaInputEncoderInterfaceCall0)(const void *, int *);
class CuteQMediaInputEncoderInterface : public QMediaInputEncoderInterface {
public:
  using QMediaInputEncoderInterface::QMediaInputEncoderInterface;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK27QMediaInputEncoderInterface12canPushFrameEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  bool QMediaInputEncoderInterface::canPushFrame() const
  bool canPushFrame() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQMediaInputEncoderInterfaceCall0 call = reinterpret_cast<CuteQMediaInputEncoderInterfaceCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }
};

//  QMediaInputEncoderInterface::~QMediaInputEncoderInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QMediaInputEncoderInterfaceD1Ev(
    QMediaInputEncoderInterface *self) {
  delete self;
}

//  bool QMediaInputEncoderInterface::canPushFrame() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QMediaInputEncoderInterface12canPushFrameEv(
    const QMediaInputEncoderInterface *self) {
  return self->canPushFrame();
}

//  a Python function taken by a CuteQMediaInputEncoderInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMediaInputEncoderInterface(
    QMediaInputEncoderInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMediaInputEncoderInterface *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMediaInputEncoderInterface::QMediaInputEncoderInterface()
extern "C" Q_DECL_EXPORT
QMediaInputEncoderInterface *ritual_ZN27QMediaInputEncoderInterfaceC1Ev() {
  return new CuteQMediaInputEncoderInterface();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMediaInputEncoderInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMediaInputEncoderInterface() {
  return new QMetaType(QMetaType::fromType<QMediaInputEncoderInterface>());
}
