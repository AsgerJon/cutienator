//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpathinterpolator_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickpathinterpolator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickPathInterpolator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQuickPathInterpolator10metaObjectEv(
    const QQuickPathInterpolator *self) {
  return self->metaObject();
}

//  void *QQuickPathInterpolator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQuickPathInterpolator11qt_metacastEPKc(
    QQuickPathInterpolator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPathInterpolator::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuickPathInterpolator11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPathInterpolator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPathInterpolator::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QQuickPathInterpolator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPathInterpolator::tr(s, c, n));
}

//  QQuickPathInterpolator::QQuickPathInterpolator(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPathInterpolator *ritual_ZN22QQuickPathInterpolatorC1EP7QObject(
    QObject *parent) {
  return new QQuickPathInterpolator(parent);
}

//  QQuickPath *QQuickPathInterpolator::path() const
extern "C" Q_DECL_EXPORT
QQuickPath *ritual_ZNK22QQuickPathInterpolator4pathEv(
    const QQuickPathInterpolator *self) {
  return self->path();
}

//  void QQuickPathInterpolator::setPath(QQuickPath *path)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator7setPathEP10QQuickPath(
    QQuickPathInterpolator *self,
    QQuickPath *path) {
  self->setPath(path);
}

//  qreal QQuickPathInterpolator::progress() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickPathInterpolator8progressEv(
    const QQuickPathInterpolator *self) {
  return self->progress();
}

//  void QQuickPathInterpolator::setProgress(qreal progress)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator11setProgressEd(
    QQuickPathInterpolator *self,
    qreal progress) {
  self->setProgress(progress);
}

//  qreal QQuickPathInterpolator::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickPathInterpolator1xEv(
    const QQuickPathInterpolator *self) {
  return self->x();
}

//  qreal QQuickPathInterpolator::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickPathInterpolator1yEv(
    const QQuickPathInterpolator *self) {
  return self->y();
}

//  qreal QQuickPathInterpolator::angle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickPathInterpolator5angleEv(
    const QQuickPathInterpolator *self) {
  return self->angle();
}

//  void QQuickPathInterpolator::pathChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator11pathChangedEv(
    QQuickPathInterpolator *self) {
  self->pathChanged();
}

//  void QQuickPathInterpolator::progressChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator15progressChangedEv(
    QQuickPathInterpolator *self) {
  self->progressChanged();
}

//  void QQuickPathInterpolator::xChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator8xChangedEv(
    QQuickPathInterpolator *self) {
  self->xChanged();
}

//  void QQuickPathInterpolator::yChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator8yChangedEv(
    QQuickPathInterpolator *self) {
  self->yChanged();
}

//  void QQuickPathInterpolator::angleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator12angleChangedEv(
    QQuickPathInterpolator *self) {
  self->angleChanged();
}

//  void QQuickPathInterpolator::_q_pathUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickPathInterpolator14_q_pathUpdatedEv(
    QQuickPathInterpolator *self) {
  self->_q_pathUpdated();
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  reads the data member QQuickPath * QQuickPathInterpolator::_path
extern "C" Q_DECL_EXPORT
QQuickPath *ritual_get_22QQuickPathInterpolator5_path(
    QQuickPathInterpolator *self) {
  return self->_path;
}

//  writes the data member QQuickPath * QQuickPathInterpolator::_path
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickPathInterpolator5_path(
    QQuickPathInterpolator *self,
    QQuickPath *value) {
  self->_path = value;
}

//  reads the data member qreal QQuickPathInterpolator::_x
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickPathInterpolator2_x(QQuickPathInterpolator *self) {
  return self->_x;
}

//  writes the data member qreal QQuickPathInterpolator::_x
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickPathInterpolator2_x(
    QQuickPathInterpolator *self,
    qreal value) {
  self->_x = value;
}

//  reads the data member qreal QQuickPathInterpolator::_y
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickPathInterpolator2_y(QQuickPathInterpolator *self) {
  return self->_y;
}

//  writes the data member qreal QQuickPathInterpolator::_y
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickPathInterpolator2_y(
    QQuickPathInterpolator *self,
    qreal value) {
  self->_y = value;
}

//  reads the data member qreal QQuickPathInterpolator::_angle
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickPathInterpolator6_angle(
    QQuickPathInterpolator *self) {
  return self->_angle;
}

//  writes the data member qreal QQuickPathInterpolator::_angle
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickPathInterpolator6_angle(
    QQuickPathInterpolator *self,
    qreal value) {
  self->_angle = value;
}

//  reads the data member qreal QQuickPathInterpolator::_progress
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickPathInterpolator9_progress(
    QQuickPathInterpolator *self) {
  return self->_progress;
}

//  writes the data member qreal QQuickPathInterpolator::_progress
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickPathInterpolator9_progress(
    QQuickPathInterpolator *self,
    qreal value) {
  self->_progress = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
