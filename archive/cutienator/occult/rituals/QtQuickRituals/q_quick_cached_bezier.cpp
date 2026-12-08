//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickCachedBezier::QQuickCachedBezier()
extern "C" Q_DECL_EXPORT
QQuickCachedBezier *ritual_ZN18QQuickCachedBezierC1Ev() {
  return new QQuickCachedBezier();
}

//  QQuickCachedBezier::~QQuickCachedBezier()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickCachedBezierD1Ev(QQuickCachedBezier *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtGui/QtGui>
#include <QtGui/private/qbezier_p.h>

//  QQuickCachedBezier::QQuickCachedBezier(const QQuickCachedBezier &other)
extern "C" Q_DECL_EXPORT
QQuickCachedBezier *ritual_ZN18QQuickCachedBezierC1ERKS_(
    const QQuickCachedBezier *other) {
  return new QQuickCachedBezier(*other);
}

//  reads the data member QBezier QQuickCachedBezier::bezier
extern "C" Q_DECL_EXPORT
QBezier *ritual_get_18QQuickCachedBezier6bezier(QQuickCachedBezier *self) {
  return &self->bezier;
}

//  writes the data member QBezier QQuickCachedBezier::bezier
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickCachedBezier6bezier(
    QQuickCachedBezier *self,
    const QBezier *value) {
  self->bezier = *value;
}

//  reads the data member int QQuickCachedBezier::element
extern "C" Q_DECL_EXPORT
int ritual_get_18QQuickCachedBezier7element(QQuickCachedBezier *self) {
  return self->element;
}

//  writes the data member int QQuickCachedBezier::element
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickCachedBezier7element(
    QQuickCachedBezier *self,
    int value) {
  self->element = value;
}

//  reads the data member qreal QQuickCachedBezier::bezLength
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickCachedBezier9bezLength(QQuickCachedBezier *self) {
  return self->bezLength;
}

//  writes the data member qreal QQuickCachedBezier::bezLength
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickCachedBezier9bezLength(
    QQuickCachedBezier *self,
    qreal value) {
  self->bezLength = value;
}

//  reads the data member qreal QQuickCachedBezier::currLength
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickCachedBezier10currLength(QQuickCachedBezier *self) {
  return self->currLength;
}

//  writes the data member qreal QQuickCachedBezier::currLength
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickCachedBezier10currLength(
    QQuickCachedBezier *self,
    qreal value) {
  self->currLength = value;
}

//  reads the data member qreal QQuickCachedBezier::p
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QQuickCachedBezier1p(QQuickCachedBezier *self) {
  return self->p;
}

//  writes the data member qreal QQuickCachedBezier::p
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickCachedBezier1p(
    QQuickCachedBezier *self,
    qreal value) {
  self->p = value;
}

//  reads the data member bool QQuickCachedBezier::isValid
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickCachedBezier7isValid(QQuickCachedBezier *self) {
  return self->isValid;
}

//  writes the data member bool QQuickCachedBezier::isValid
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickCachedBezier7isValid(
    QQuickCachedBezier *self,
    bool value) {
  self->isValid = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  the QMetaType of QQuickCachedBezier, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickCachedBezier() {
  return new QMetaType(QMetaType::fromType<QQuickCachedBezier>());
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
