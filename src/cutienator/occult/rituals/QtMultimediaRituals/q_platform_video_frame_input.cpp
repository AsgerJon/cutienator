//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformvideoframeinput_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qplatformvideoframeinput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtMultimedia/qvideoframeformat.h>

//  const QMetaObject *QPlatformVideoFrameInput::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QPlatformVideoFrameInput10metaObjectEv(
    const QPlatformVideoFrameInput *self) {
  return self->metaObject();
}

//  void *QPlatformVideoFrameInput::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QPlatformVideoFrameInput11qt_metacastEPKc(
    QPlatformVideoFrameInput *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlatformVideoFrameInput::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QPlatformVideoFrameInput11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlatformVideoFrameInput *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlatformVideoFrameInput::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QPlatformVideoFrameInput2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformVideoFrameInput::tr(s, c, n));
}

//  QPlatformVideoFrameInput::QPlatformVideoFrameInput(QVideoFrameFormat
//      format)
extern "C" Q_DECL_EXPORT
QPlatformVideoFrameInput *ritual_ZN24QPlatformVideoFrameInputC1E17QVideoFrameFormat(
    const QVideoFrameFormat *format) {
  return new QPlatformVideoFrameInput(*format);
}

//  void QPlatformVideoFrameInput::setActive(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformVideoFrameInput9setActiveEb(
    QPlatformVideoFrameInput *self,
    bool a0) {
  self->setActive(a0);
}

//  bool QPlatformVideoFrameInput::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QPlatformVideoFrameInput8isActiveEv(
    const QPlatformVideoFrameInput *self) {
  return self->isActive();
}

//  QVideoFrameFormat QPlatformVideoFrameInput::frameFormat() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_ZNK24QPlatformVideoFrameInput11frameFormatEv(
    const QPlatformVideoFrameInput *self) {
  return new QVideoFrameFormat(self->frameFormat());
}

//  QString QPlatformVideoFrameInput::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QPlatformVideoFrameInput11errorStringEv(
    const QPlatformVideoFrameInput *self) {
  return new QString(self->errorString());
}

//  QMediaInputEncoderInterface *QPlatformVideoFrameInput::encoderInterface()
//      const
extern "C" Q_DECL_EXPORT
QMediaInputEncoderInterface *ritual_ZNK24QPlatformVideoFrameInput16encoderInterfaceEv(
    const QPlatformVideoFrameInput *self) {
  return self->encoderInterface();
}

//  void
//      QPlatformVideoFrameInput::setEncoderInterface(QMediaInputEncoderInter
//      face *encoderInterface)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformVideoFrameInput19setEncoderInterfaceEP27QMediaInputEncoderInterface(
    QPlatformVideoFrameInput *self,
    QMediaInputEncoderInterface *encoderInterface) {
  self->setEncoderInterface(encoderInterface);
}

//  void QPlatformVideoFrameInput::encoderUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformVideoFrameInput14encoderUpdatedEv(
    QPlatformVideoFrameInput *self) {
  self->encoderUpdated();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QMediaInputEncoderInterface *
//      QPlatformVideoFrameInput::m_encoderInterface
extern "C" Q_DECL_EXPORT
QMediaInputEncoderInterface *ritual_get_24QPlatformVideoFrameInput18m_encoderInterface(
    QPlatformVideoFrameInput *self) {
  return self->m_encoderInterface;
}

//  writes the data member QMediaInputEncoderInterface *
//      QPlatformVideoFrameInput::m_encoderInterface
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformVideoFrameInput18m_encoderInterface(
    QPlatformVideoFrameInput *self,
    QMediaInputEncoderInterface *value) {
  self->m_encoderInterface = value;
}

//  reads the data member QVideoFrameFormat
//      QPlatformVideoFrameInput::m_format
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_get_24QPlatformVideoFrameInput8m_format(
    QPlatformVideoFrameInput *self) {
  return &self->m_format;
}

//  writes the data member QVideoFrameFormat
//      QPlatformVideoFrameInput::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformVideoFrameInput8m_format(
    QPlatformVideoFrameInput *self,
    const QVideoFrameFormat *value) {
  self->m_format = *value;
}
