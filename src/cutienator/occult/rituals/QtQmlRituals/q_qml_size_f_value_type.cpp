//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>

//  void QQmlSizeFValueType::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlSizeFValueType20qt_qmlMarker_foreignEv(
    QQmlSizeFValueType *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlSizeFValueType::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlSizeFValueType21qt_qmlMarker_extendedEv(
    QQmlSizeFValueType *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlSizeFValueType::QQmlSizeFValueType()
extern "C" Q_DECL_EXPORT
QQmlSizeFValueType *ritual_ZN18QQmlSizeFValueTypeC1Ev() {
  return new QQmlSizeFValueType();
}

//  QQmlSizeFValueType::QQmlSizeFValueType(const QSizeF &size)
extern "C" Q_DECL_EXPORT
QQmlSizeFValueType *ritual_ZN18QQmlSizeFValueTypeC1ERK6QSizeF(
    const QSizeF *size) {
  return new QQmlSizeFValueType(*size);
}

//  QQmlSizeFValueType::QQmlSizeFValueType(const QSize &size)
extern "C" Q_DECL_EXPORT
QQmlSizeFValueType *ritual_ZN18QQmlSizeFValueTypeC1ERK5QSize(
    const QSize *size) {
  return new QQmlSizeFValueType(*size);
}

//  QString QQmlSizeFValueType::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlSizeFValueType8toStringEv(
    const QQmlSizeFValueType *self) {
  return new QString(self->toString());
}

//  qreal QQmlSizeFValueType::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlSizeFValueType5widthEv(
    const QQmlSizeFValueType *self) {
  return self->width();
}

//  qreal QQmlSizeFValueType::height() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QQmlSizeFValueType6heightEv(
    const QQmlSizeFValueType *self) {
  return self->height();
}

//  void QQmlSizeFValueType::setWidth(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlSizeFValueType8setWidthEd(
    QQmlSizeFValueType *self,
    qreal a0) {
  self->setWidth(a0);
}

//  void QQmlSizeFValueType::setHeight(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlSizeFValueType9setHeightEd(
    QQmlSizeFValueType *self,
    qreal a0) {
  self->setHeight(a0);
}

//  QQmlSizeFValueType::~QQmlSizeFValueType()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlSizeFValueTypeD1Ev(QQmlSizeFValueType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlSizeFValueType::QQmlSizeFValueType(const QQmlSizeFValueType &other)
extern "C" Q_DECL_EXPORT
QQmlSizeFValueType *ritual_ZN18QQmlSizeFValueTypeC1ERKS_(
    const QQmlSizeFValueType *other) {
  return new QQmlSizeFValueType(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSizeFValueType, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSizeFValueType() {
  return new QMetaType(QMetaType::fromType<QQmlSizeFValueType>());
}

//  the meta-object moc wrote for QQmlSizeFValueType, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlSizeFValueType() {
  return &QQmlSizeFValueType::staticMetaObject;
}
