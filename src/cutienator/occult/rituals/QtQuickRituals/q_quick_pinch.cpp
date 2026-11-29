//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpincharea_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickpincharea_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickPinch::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QQuickPinch10metaObjectEv(
    const QQuickPinch *self) {
  return self->metaObject();
}

//  void *QQuickPinch::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QQuickPinch11qt_metacastEPKc(
    QQuickPinch *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPinch::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QQuickPinch11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPinch *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPinch::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QQuickPinch2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPinch::tr(s, c, n));
}

//  QQuickPinch::QQuickPinch()
extern "C" Q_DECL_EXPORT
QQuickPinch *ritual_ZN11QQuickPinchC1Ev() {
  return new QQuickPinch();
}

//  QQuickItem *QQuickPinch::target() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK11QQuickPinch6targetEv(const QQuickPinch *self) {
  return self->target();
}

//  void QQuickPinch::setTarget(QQuickItem *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch9setTargetEP10QQuickItem(
    QQuickPinch *self,
    QQuickItem *target) {
  self->setTarget(target);
}

//  void QQuickPinch::resetTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch11resetTargetEv(QQuickPinch *self) {
  self->resetTarget();
}

//  qreal QQuickPinch::minimumScale() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch12minimumScaleEv(const QQuickPinch *self) {
  return self->minimumScale();
}

//  void QQuickPinch::setMinimumScale(qreal s)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch15setMinimumScaleEd(QQuickPinch *self, qreal s) {
  self->setMinimumScale(s);
}

//  qreal QQuickPinch::maximumScale() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch12maximumScaleEv(const QQuickPinch *self) {
  return self->maximumScale();
}

//  void QQuickPinch::setMaximumScale(qreal s)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch15setMaximumScaleEd(QQuickPinch *self, qreal s) {
  self->setMaximumScale(s);
}

//  qreal QQuickPinch::minimumRotation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch15minimumRotationEv(const QQuickPinch *self) {
  return self->minimumRotation();
}

//  void QQuickPinch::setMinimumRotation(qreal r)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch18setMinimumRotationEd(
    QQuickPinch *self,
    qreal r) {
  self->setMinimumRotation(r);
}

//  qreal QQuickPinch::maximumRotation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch15maximumRotationEv(const QQuickPinch *self) {
  return self->maximumRotation();
}

//  void QQuickPinch::setMaximumRotation(qreal r)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch18setMaximumRotationEd(
    QQuickPinch *self,
    qreal r) {
  self->setMaximumRotation(r);
}

//  Axis QQuickPinch::axis() const
extern "C" Q_DECL_EXPORT
QQuickPinch::Axis ritual_ZNK11QQuickPinch4axisEv(const QQuickPinch *self) {
  return self->axis();
}

//  void QQuickPinch::setAxis(Axis a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch7setAxisENS_4AxisE(
    QQuickPinch *self,
    QQuickPinch::Axis a) {
  self->setAxis(a);
}

//  qreal QQuickPinch::xmin() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch4xminEv(const QQuickPinch *self) {
  return self->xmin();
}

//  void QQuickPinch::setXmin(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch7setXminEd(QQuickPinch *self, qreal x) {
  self->setXmin(x);
}

//  qreal QQuickPinch::xmax() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch4xmaxEv(const QQuickPinch *self) {
  return self->xmax();
}

//  void QQuickPinch::setXmax(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch7setXmaxEd(QQuickPinch *self, qreal x) {
  self->setXmax(x);
}

//  qreal QQuickPinch::ymin() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch4yminEv(const QQuickPinch *self) {
  return self->ymin();
}

//  void QQuickPinch::setYmin(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch7setYminEd(QQuickPinch *self, qreal y) {
  self->setYmin(y);
}

//  qreal QQuickPinch::ymax() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QQuickPinch4ymaxEv(const QQuickPinch *self) {
  return self->ymax();
}

//  void QQuickPinch::setYmax(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch7setYmaxEd(QQuickPinch *self, qreal y) {
  self->setYmax(y);
}

//  bool QQuickPinch::active() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQuickPinch6activeEv(const QQuickPinch *self) {
  return self->active();
}

//  void QQuickPinch::setActive(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch9setActiveEb(QQuickPinch *self, bool a) {
  self->setActive(a);
}

//  void QQuickPinch::targetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch13targetChangedEv(QQuickPinch *self) {
  self->targetChanged();
}

//  void QQuickPinch::minimumScaleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch19minimumScaleChangedEv(QQuickPinch *self) {
  self->minimumScaleChanged();
}

//  void QQuickPinch::maximumScaleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch19maximumScaleChangedEv(QQuickPinch *self) {
  self->maximumScaleChanged();
}

//  void QQuickPinch::minimumRotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch22minimumRotationChangedEv(QQuickPinch *self) {
  self->minimumRotationChanged();
}

//  void QQuickPinch::maximumRotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch22maximumRotationChangedEv(QQuickPinch *self) {
  self->maximumRotationChanged();
}

//  void QQuickPinch::dragAxisChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch15dragAxisChangedEv(QQuickPinch *self) {
  self->dragAxisChanged();
}

//  void QQuickPinch::minimumXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch15minimumXChangedEv(QQuickPinch *self) {
  self->minimumXChanged();
}

//  void QQuickPinch::maximumXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch15maximumXChangedEv(QQuickPinch *self) {
  self->maximumXChanged();
}

//  void QQuickPinch::minimumYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch15minimumYChangedEv(QQuickPinch *self) {
  self->minimumYChanged();
}

//  void QQuickPinch::maximumYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch15maximumYChangedEv(QQuickPinch *self) {
  self->maximumYChanged();
}

//  void QQuickPinch::activeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQuickPinch13activeChangedEv(QQuickPinch *self) {
  self->activeChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickItem * QQuickPinch::m_target
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_11QQuickPinch8m_target(QQuickPinch *self) {
  return self->m_target;
}

//  writes the data member QQuickItem * QQuickPinch::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch8m_target(
    QQuickPinch *self,
    QQuickItem *value) {
  self->m_target = value;
}

//  reads the data member qreal QQuickPinch::m_minScale
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch10m_minScale(QQuickPinch *self) {
  return self->m_minScale;
}

//  writes the data member qreal QQuickPinch::m_minScale
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch10m_minScale(QQuickPinch *self, qreal value) {
  self->m_minScale = value;
}

//  reads the data member qreal QQuickPinch::m_maxScale
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch10m_maxScale(QQuickPinch *self) {
  return self->m_maxScale;
}

//  writes the data member qreal QQuickPinch::m_maxScale
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch10m_maxScale(QQuickPinch *self, qreal value) {
  self->m_maxScale = value;
}

//  reads the data member qreal QQuickPinch::m_minRotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch13m_minRotation(QQuickPinch *self) {
  return self->m_minRotation;
}

//  writes the data member qreal QQuickPinch::m_minRotation
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch13m_minRotation(
    QQuickPinch *self,
    qreal value) {
  self->m_minRotation = value;
}

//  reads the data member qreal QQuickPinch::m_maxRotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch13m_maxRotation(QQuickPinch *self) {
  return self->m_maxRotation;
}

//  writes the data member qreal QQuickPinch::m_maxRotation
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch13m_maxRotation(
    QQuickPinch *self,
    qreal value) {
  self->m_maxRotation = value;
}

//  reads the data member Axis QQuickPinch::m_axis
extern "C" Q_DECL_EXPORT
QQuickPinch::Axis ritual_get_11QQuickPinch6m_axis(QQuickPinch *self) {
  return self->m_axis;
}

//  writes the data member Axis QQuickPinch::m_axis
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch6m_axis(
    QQuickPinch *self,
    QQuickPinch::Axis value) {
  self->m_axis = value;
}

//  reads the data member qreal QQuickPinch::m_xmin
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch6m_xmin(QQuickPinch *self) {
  return self->m_xmin;
}

//  writes the data member qreal QQuickPinch::m_xmin
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch6m_xmin(QQuickPinch *self, qreal value) {
  self->m_xmin = value;
}

//  reads the data member qreal QQuickPinch::m_xmax
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch6m_xmax(QQuickPinch *self) {
  return self->m_xmax;
}

//  writes the data member qreal QQuickPinch::m_xmax
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch6m_xmax(QQuickPinch *self, qreal value) {
  self->m_xmax = value;
}

//  reads the data member qreal QQuickPinch::m_ymin
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch6m_ymin(QQuickPinch *self) {
  return self->m_ymin;
}

//  writes the data member qreal QQuickPinch::m_ymin
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch6m_ymin(QQuickPinch *self, qreal value) {
  self->m_ymin = value;
}

//  reads the data member qreal QQuickPinch::m_ymax
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QQuickPinch6m_ymax(QQuickPinch *self) {
  return self->m_ymax;
}

//  writes the data member qreal QQuickPinch::m_ymax
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch6m_ymax(QQuickPinch *self, qreal value) {
  self->m_ymax = value;
}

//  reads the data member bool QQuickPinch::m_active
extern "C" Q_DECL_EXPORT
bool ritual_get_11QQuickPinch8m_active(QQuickPinch *self) {
  return self->m_active;
}

//  writes the data member bool QQuickPinch::m_active
extern "C" Q_DECL_EXPORT
void ritual_set_11QQuickPinch8m_active(QQuickPinch *self, bool value) {
  self->m_active = value;
}
