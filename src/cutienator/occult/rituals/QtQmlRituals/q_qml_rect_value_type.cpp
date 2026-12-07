//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>

//  void QQmlRectValueType::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueType22qt_qmlMarker_anonymousEv(
    QQmlRectValueType *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlRectValueType::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueType20qt_qmlMarker_foreignEv(
    QQmlRectValueType *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlRectValueType::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueType21qt_qmlMarker_extendedEv(
    QQmlRectValueType *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlRectValueType::QQmlRectValueType()
extern "C" Q_DECL_EXPORT
QQmlRectValueType *ritual_ZN17QQmlRectValueTypeC1Ev() {
  return new QQmlRectValueType();
}

//  QQmlRectValueType::QQmlRectValueType(const QRect &rect)
extern "C" Q_DECL_EXPORT
QQmlRectValueType *ritual_ZN17QQmlRectValueTypeC1ERK5QRect(
    const QRect *rect) {
  return new QQmlRectValueType(*rect);
}

//  QQmlRectValueType::QQmlRectValueType(const QRectF &rect)
extern "C" Q_DECL_EXPORT
QQmlRectValueType *ritual_ZN17QQmlRectValueTypeC1ERK6QRectF(
    const QRectF *rect) {
  return new QQmlRectValueType(*rect);
}

//  QString QQmlRectValueType::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQmlRectValueType8toStringEv(
    const QQmlRectValueType *self) {
  return new QString(self->toString());
}

//  int QQmlRectValueType::x() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType1xEv(const QQmlRectValueType *self) {
  return self->x();
}

//  int QQmlRectValueType::y() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType1yEv(const QQmlRectValueType *self) {
  return self->y();
}

//  void QQmlRectValueType::setX(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueType4setXEi(QQmlRectValueType *self, int a0) {
  self->setX(a0);
}

//  void QQmlRectValueType::setY(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueType4setYEi(QQmlRectValueType *self, int a0) {
  self->setY(a0);
}

//  int QQmlRectValueType::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType5widthEv(const QQmlRectValueType *self) {
  return self->width();
}

//  int QQmlRectValueType::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType6heightEv(const QQmlRectValueType *self) {
  return self->height();
}

//  void QQmlRectValueType::setWidth(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueType8setWidthEi(
    QQmlRectValueType *self,
    int a0) {
  self->setWidth(a0);
}

//  void QQmlRectValueType::setHeight(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueType9setHeightEi(
    QQmlRectValueType *self,
    int a0) {
  self->setHeight(a0);
}

//  int QQmlRectValueType::left() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType4leftEv(const QQmlRectValueType *self) {
  return self->left();
}

//  int QQmlRectValueType::right() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType5rightEv(const QQmlRectValueType *self) {
  return self->right();
}

//  int QQmlRectValueType::top() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType3topEv(const QQmlRectValueType *self) {
  return self->top();
}

//  int QQmlRectValueType::bottom() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQmlRectValueType6bottomEv(const QQmlRectValueType *self) {
  return self->bottom();
}

//  QQmlRectValueType::~QQmlRectValueType()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlRectValueTypeD1Ev(QQmlRectValueType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlRectValueType::QQmlRectValueType(const QQmlRectValueType &other)
extern "C" Q_DECL_EXPORT
QQmlRectValueType *ritual_ZN17QQmlRectValueTypeC1ERKS_(
    const QQmlRectValueType *other) {
  return new QQmlRectValueType(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlRectValueType, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlRectValueType() {
  return new QMetaType(QMetaType::fromType<QQmlRectValueType>());
}

//  the meta-object moc wrote for QQmlRectValueType, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlRectValueType() {
  return &QQmlRectValueType::staticMetaObject;
}
