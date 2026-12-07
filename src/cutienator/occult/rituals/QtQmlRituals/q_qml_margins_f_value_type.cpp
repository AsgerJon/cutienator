//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvaluetype_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvaluetype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmargins.h>
#include <QtCore/qstring.h>

//  void QQmlMarginsFValueType::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueType22qt_qmlMarker_anonymousEv(
    QQmlMarginsFValueType *self) {
  self->qt_qmlMarker_anonymous();
}

//  void QQmlMarginsFValueType::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueType20qt_qmlMarker_foreignEv(
    QQmlMarginsFValueType *self) {
  self->qt_qmlMarker_foreign();
}

//  void QQmlMarginsFValueType::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueType21qt_qmlMarker_extendedEv(
    QQmlMarginsFValueType *self) {
  self->qt_qmlMarker_extended();
}

//  QQmlMarginsFValueType::QQmlMarginsFValueType()
extern "C" Q_DECL_EXPORT
QQmlMarginsFValueType *ritual_ZN21QQmlMarginsFValueTypeC1Ev() {
  return new QQmlMarginsFValueType();
}

//  QQmlMarginsFValueType::QQmlMarginsFValueType(const QMarginsF &margins)
extern "C" Q_DECL_EXPORT
QQmlMarginsFValueType *ritual_ZN21QQmlMarginsFValueTypeC1ERK9QMarginsF(
    const QMarginsF *margins) {
  return new QQmlMarginsFValueType(*margins);
}

//  QQmlMarginsFValueType::QQmlMarginsFValueType(const QMargins &margins)
extern "C" Q_DECL_EXPORT
QQmlMarginsFValueType *ritual_ZN21QQmlMarginsFValueTypeC1ERK8QMargins(
    const QMargins *margins) {
  return new QQmlMarginsFValueType(*margins);
}

//  QString QQmlMarginsFValueType::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQmlMarginsFValueType8toStringEv(
    const QQmlMarginsFValueType *self) {
  return new QString(self->toString());
}

//  qreal QQmlMarginsFValueType::left() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQmlMarginsFValueType4leftEv(
    const QQmlMarginsFValueType *self) {
  return self->left();
}

//  qreal QQmlMarginsFValueType::right() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQmlMarginsFValueType5rightEv(
    const QQmlMarginsFValueType *self) {
  return self->right();
}

//  qreal QQmlMarginsFValueType::top() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQmlMarginsFValueType3topEv(
    const QQmlMarginsFValueType *self) {
  return self->top();
}

//  qreal QQmlMarginsFValueType::bottom() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQmlMarginsFValueType6bottomEv(
    const QQmlMarginsFValueType *self) {
  return self->bottom();
}

//  void QQmlMarginsFValueType::setLeft(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueType7setLeftEd(
    QQmlMarginsFValueType *self,
    qreal a0) {
  self->setLeft(a0);
}

//  void QQmlMarginsFValueType::setRight(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueType8setRightEd(
    QQmlMarginsFValueType *self,
    qreal a0) {
  self->setRight(a0);
}

//  void QQmlMarginsFValueType::setTop(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueType6setTopEd(
    QQmlMarginsFValueType *self,
    qreal a0) {
  self->setTop(a0);
}

//  void QQmlMarginsFValueType::setBottom(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueType9setBottomEd(
    QQmlMarginsFValueType *self,
    qreal a0) {
  self->setBottom(a0);
}

//  QQmlMarginsFValueType::~QQmlMarginsFValueType()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlMarginsFValueTypeD1Ev(QQmlMarginsFValueType *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlMarginsFValueType::QQmlMarginsFValueType(const QQmlMarginsFValueType
//      &other)
extern "C" Q_DECL_EXPORT
QQmlMarginsFValueType *ritual_ZN21QQmlMarginsFValueTypeC1ERKS_(
    const QQmlMarginsFValueType *other) {
  return new QQmlMarginsFValueType(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlMarginsFValueType, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlMarginsFValueType() {
  return new QMetaType(QMetaType::fromType<QQmlMarginsFValueType>());
}

//  the meta-object moc wrote for QQmlMarginsFValueType, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlMarginsFValueType() {
  return &QQmlMarginsFValueType::staticMetaObject;
}
