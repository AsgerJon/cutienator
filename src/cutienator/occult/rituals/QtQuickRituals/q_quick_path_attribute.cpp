//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickPathAttribute::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QQuickPathAttribute10metaObjectEv(
    const QQuickPathAttribute *self) {
  return self->metaObject();
}

//  void *QQuickPathAttribute::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QQuickPathAttribute11qt_metacastEPKc(
    QQuickPathAttribute *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPathAttribute::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQuickPathAttribute11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPathAttribute *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPathAttribute::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQuickPathAttribute2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPathAttribute::tr(s, c, n));
}

//  QQuickPathAttribute::QQuickPathAttribute(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPathAttribute *ritual_ZN19QQuickPathAttributeC1EP7QObject(
    QObject *parent) {
  return new QQuickPathAttribute(parent);
}

//  QString QQuickPathAttribute::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QQuickPathAttribute4nameEv(
    const QQuickPathAttribute *self) {
  return new QString(self->name());
}

//  void QQuickPathAttribute::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickPathAttribute7setNameERK7QString(
    QQuickPathAttribute *self,
    const QString *name) {
  self->setName(*name);
}

//  qreal QQuickPathAttribute::value() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK19QQuickPathAttribute5valueEv(
    const QQuickPathAttribute *self) {
  return self->value();
}

//  void QQuickPathAttribute::setValue(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickPathAttribute8setValueEd(
    QQuickPathAttribute *self,
    qreal value) {
  self->setValue(value);
}

//  void QQuickPathAttribute::nameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickPathAttribute11nameChangedEv(
    QQuickPathAttribute *self) {
  self->nameChanged();
}

//  void QQuickPathAttribute::valueChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickPathAttribute12valueChangedEv(
    QQuickPathAttribute *self) {
  self->valueChanged();
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  reads the data member QString QQuickPathAttribute::_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQuickPathAttribute5_name(QQuickPathAttribute *self) {
  return new QString(self->_name);
}

//  writes the data member QString QQuickPathAttribute::_name
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickPathAttribute5_name(
    QQuickPathAttribute *self,
    const QString *value) {
  self->_name = *value;
}

//  reads the data member qreal QQuickPathAttribute::_value
extern "C" Q_DECL_EXPORT
qreal ritual_get_19QQuickPathAttribute6_value(QQuickPathAttribute *self) {
  return self->_value;
}

//  writes the data member qreal QQuickPathAttribute::_value
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickPathAttribute6_value(
    QQuickPathAttribute *self,
    qreal value) {
  self->_value = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
