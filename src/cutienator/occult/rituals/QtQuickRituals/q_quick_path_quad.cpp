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

//  const QMetaObject *QQuickPathQuad::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQuickPathQuad10metaObjectEv(
    const QQuickPathQuad *self) {
  return self->metaObject();
}

//  void *QQuickPathQuad::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQuickPathQuad11qt_metacastEPKc(
    QQuickPathQuad *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPathQuad::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickPathQuad11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPathQuad *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPathQuad::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQuickPathQuad2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPathQuad::tr(s, c, n));
}

//  QQuickPathQuad::QQuickPathQuad(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPathQuad *ritual_ZN14QQuickPathQuadC1EP7QObject(QObject *parent) {
  return new QQuickPathQuad(parent);
}

//  qreal QQuickPathQuad::controlX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathQuad8controlXEv(const QQuickPathQuad *self) {
  return self->controlX();
}

//  void QQuickPathQuad::setControlX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad11setControlXEd(
    QQuickPathQuad *self,
    qreal x) {
  self->setControlX(x);
}

//  qreal QQuickPathQuad::controlY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathQuad8controlYEv(const QQuickPathQuad *self) {
  return self->controlY();
}

//  void QQuickPathQuad::setControlY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad11setControlYEd(
    QQuickPathQuad *self,
    qreal y) {
  self->setControlY(y);
}

//  qreal QQuickPathQuad::relativeControlX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathQuad16relativeControlXEv(
    const QQuickPathQuad *self) {
  return self->relativeControlX();
}

//  void QQuickPathQuad::setRelativeControlX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad19setRelativeControlXEd(
    QQuickPathQuad *self,
    qreal x) {
  self->setRelativeControlX(x);
}

//  bool QQuickPathQuad::hasRelativeControlX()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QQuickPathQuad19hasRelativeControlXEv(QQuickPathQuad *self) {
  return self->hasRelativeControlX();
}

//  qreal QQuickPathQuad::relativeControlY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathQuad16relativeControlYEv(
    const QQuickPathQuad *self) {
  return self->relativeControlY();
}

//  void QQuickPathQuad::setRelativeControlY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad19setRelativeControlYEd(
    QQuickPathQuad *self,
    qreal y) {
  self->setRelativeControlY(y);
}

//  bool QQuickPathQuad::hasRelativeControlY()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QQuickPathQuad19hasRelativeControlYEv(QQuickPathQuad *self) {
  return self->hasRelativeControlY();
}

//  void QQuickPathQuad::addToPath(QPainterPath &path, const QQuickPathData
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad9addToPathER12QPainterPathRK14QQuickPathData(
    QQuickPathQuad *self,
    QPainterPath *path,
    const QQuickPathData *a1) {
  self->addToPath(*path, *a1);
}

//  void QQuickPathQuad::controlXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad15controlXChangedEv(QQuickPathQuad *self) {
  self->controlXChanged();
}

//  void QQuickPathQuad::controlYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad15controlYChangedEv(QQuickPathQuad *self) {
  self->controlYChanged();
}

//  void QQuickPathQuad::relativeControlXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad23relativeControlXChangedEv(
    QQuickPathQuad *self) {
  self->relativeControlXChanged();
}

//  void QQuickPathQuad::relativeControlYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathQuad23relativeControlYChangedEv(
    QQuickPathQuad *self) {
  self->relativeControlYChanged();
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  reads the data member qreal QQuickPathQuad::_controlX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickPathQuad9_controlX(QQuickPathQuad *self) {
  return self->_controlX;
}

//  writes the data member qreal QQuickPathQuad::_controlX
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathQuad9_controlX(
    QQuickPathQuad *self,
    qreal value) {
  self->_controlX = value;
}

//  reads the data member qreal QQuickPathQuad::_controlY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickPathQuad9_controlY(QQuickPathQuad *self) {
  return self->_controlY;
}

//  writes the data member qreal QQuickPathQuad::_controlY
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathQuad9_controlY(
    QQuickPathQuad *self,
    qreal value) {
  self->_controlY = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
