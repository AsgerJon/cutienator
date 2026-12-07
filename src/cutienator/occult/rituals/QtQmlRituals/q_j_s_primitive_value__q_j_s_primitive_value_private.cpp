//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qjsprimitivevalue.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate()
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Ev() {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate();
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(QJS
//      PrimitiveUndefined a0)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1E21QJSPrimitiveUndefined(
    const QJSPrimitiveUndefined *a0) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(*a0);
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(QJS
//      PrimitiveNull a0)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1E16QJSPrimitiveNull(
    const QJSPrimitiveNull *a0) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(*a0);
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(boo
//      l b)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Eb(
    bool b) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(b);
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(int
//      i)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Ei(
    int i) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(i);
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(dou
//      ble d)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Ed(
    double d) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(d);
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(QSt
//      ring s)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1E7QString(
    const QString *s) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(*s);
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(con
//      st QJSPrimitiveValuePrivate &other)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1ERKS0_(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *other) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(*other);
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(QJS
//      PrimitiveValuePrivate &&other)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1EOS0_(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *other) {
  return new QJSPrimitiveValue::QJSPrimitiveValuePrivate(std::move(*other));
}

//  QJSPrimitiveValuePrivate
//      &QJSPrimitiveValue::QJSPrimitiveValuePrivate::operator=(const
//      QJSPrimitiveValuePrivate &other)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateaSERKS0_(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *self,
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *other) {
  return &(self->operator=(*other));
}

//  QJSPrimitiveValuePrivate &QJSPrimitiveValue::QJSPrimitiveValuePrivate::op
//      erator=(QJSPrimitiveValuePrivate &&other)
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::QJSPrimitiveValuePrivate *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateaSEOS0_(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *self,
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *other) {
  return &(self->operator=(std::move(*other)));
}

//  QJSPrimitiveValue::QJSPrimitiveValuePrivate::~QJSPrimitiveValuePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateD1Ev(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  delete self;
}

//  Type QJSPrimitiveValue::QJSPrimitiveValuePrivate::type() const
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::Type ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate4typeEv(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return self->type();
}

//  bool QJSPrimitiveValue::QJSPrimitiveValuePrivate::getBool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate7getBoolEv(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return self->getBool();
}

//  int QJSPrimitiveValue::QJSPrimitiveValuePrivate::getInt() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate6getIntEv(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return self->getInt();
}

//  double QJSPrimitiveValue::QJSPrimitiveValuePrivate::getDouble() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate9getDoubleEv(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return self->getDouble();
}

//  QString QJSPrimitiveValue::QJSPrimitiveValuePrivate::getString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate9getStringEv(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return new QString(self->getString());
}

//  QMetaType QJSPrimitiveValue::QJSPrimitiveValuePrivate::metaType() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate8metaTypeEv(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return new QMetaType(self->metaType());
}

//  void *QJSPrimitiveValue::QJSPrimitiveValuePrivate::data()
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivate4dataEv(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return self->data();
}

//  const void *QJSPrimitiveValue::QJSPrimitiveValuePrivate::data() const
extern "C" Q_DECL_EXPORT
const void *ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate4dataEv(
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return self->data();
}

//  bool QJSPrimitiveValue::QJSPrimitiveValuePrivate::assignSimple(const
//      QJSPrimitiveValuePrivate &other)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivate12assignSimpleERKS0_(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *self,
    const QJSPrimitiveValue::QJSPrimitiveValuePrivate *other) {
  return self->assignSimple(*other);
}

//  reads the data member Type
//      QJSPrimitiveValue::QJSPrimitiveValuePrivate::m_type
extern "C" Q_DECL_EXPORT
QJSPrimitiveValue::Type ritual_get_17QJSPrimitiveValue24QJSPrimitiveValuePrivate6m_type(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *self) {
  return self->m_type;
}

//  writes the data member Type
//      QJSPrimitiveValue::QJSPrimitiveValuePrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_17QJSPrimitiveValue24QJSPrimitiveValuePrivate6m_type(
    QJSPrimitiveValue::QJSPrimitiveValuePrivate *self,
    QJSPrimitiveValue::Type value) {
  self->m_type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QJSPrimitiveValue::QJSPrimitiveValuePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QJSPrimitiveValue_QJSPrimitiveValuePrivate() {
  return new QMetaType(QMetaType::fromType<QJSPrimitiveValue::QJSPrimitiveValuePrivate>());
}
