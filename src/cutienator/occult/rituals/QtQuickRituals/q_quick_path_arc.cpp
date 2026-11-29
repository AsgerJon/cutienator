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

//  const QMetaObject *QQuickPathArc::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QQuickPathArc10metaObjectEv(
    const QQuickPathArc *self) {
  return self->metaObject();
}

//  void *QQuickPathArc::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QQuickPathArc11qt_metacastEPKc(
    QQuickPathArc *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPathArc::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QQuickPathArc11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPathArc *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPathArc::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QQuickPathArc2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPathArc::tr(s, c, n));
}

//  QQuickPathArc::QQuickPathArc(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPathArc *ritual_ZN13QQuickPathArcC1EP7QObject(QObject *parent) {
  return new QQuickPathArc(parent);
}

//  qreal QQuickPathArc::radiusX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QQuickPathArc7radiusXEv(const QQuickPathArc *self) {
  return self->radiusX();
}

//  void QQuickPathArc::setRadiusX(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc10setRadiusXEd(QQuickPathArc *self, qreal a0) {
  self->setRadiusX(a0);
}

//  qreal QQuickPathArc::radiusY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QQuickPathArc7radiusYEv(const QQuickPathArc *self) {
  return self->radiusY();
}

//  void QQuickPathArc::setRadiusY(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc10setRadiusYEd(QQuickPathArc *self, qreal a0) {
  self->setRadiusY(a0);
}

//  bool QQuickPathArc::useLargeArc() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQuickPathArc11useLargeArcEv(const QQuickPathArc *self) {
  return self->useLargeArc();
}

//  void QQuickPathArc::setUseLargeArc(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc14setUseLargeArcEb(
    QQuickPathArc *self,
    bool a0) {
  self->setUseLargeArc(a0);
}

//  ArcDirection QQuickPathArc::direction() const
extern "C" Q_DECL_EXPORT
QQuickPathArc::ArcDirection ritual_ZNK13QQuickPathArc9directionEv(
    const QQuickPathArc *self) {
  return self->direction();
}

//  void QQuickPathArc::setDirection(ArcDirection direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc12setDirectionENS_12ArcDirectionE(
    QQuickPathArc *self,
    QQuickPathArc::ArcDirection direction) {
  self->setDirection(direction);
}

//  qreal QQuickPathArc::xAxisRotation() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QQuickPathArc13xAxisRotationEv(const QQuickPathArc *self) {
  return self->xAxisRotation();
}

//  void QQuickPathArc::setXAxisRotation(qreal rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc16setXAxisRotationEd(
    QQuickPathArc *self,
    qreal rotation) {
  self->setXAxisRotation(rotation);
}

//  void QQuickPathArc::addToPath(QPainterPath &path, const QQuickPathData
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc9addToPathER12QPainterPathRK14QQuickPathData(
    QQuickPathArc *self,
    QPainterPath *path,
    const QQuickPathData *a1) {
  self->addToPath(*path, *a1);
}

//  void QQuickPathArc::radiusXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc14radiusXChangedEv(QQuickPathArc *self) {
  self->radiusXChanged();
}

//  void QQuickPathArc::radiusYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc14radiusYChangedEv(QQuickPathArc *self) {
  self->radiusYChanged();
}

//  void QQuickPathArc::useLargeArcChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc18useLargeArcChangedEv(QQuickPathArc *self) {
  self->useLargeArcChanged();
}

//  void QQuickPathArc::directionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc16directionChangedEv(QQuickPathArc *self) {
  self->directionChanged();
}

//  void QQuickPathArc::xAxisRotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQuickPathArc20xAxisRotationChangedEv(QQuickPathArc *self) {
  self->xAxisRotationChanged();
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  reads the data member qreal QQuickPathArc::_radiusX
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QQuickPathArc8_radiusX(QQuickPathArc *self) {
  return self->_radiusX;
}

//  writes the data member qreal QQuickPathArc::_radiusX
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuickPathArc8_radiusX(QQuickPathArc *self, qreal value) {
  self->_radiusX = value;
}

//  reads the data member qreal QQuickPathArc::_radiusY
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QQuickPathArc8_radiusY(QQuickPathArc *self) {
  return self->_radiusY;
}

//  writes the data member qreal QQuickPathArc::_radiusY
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuickPathArc8_radiusY(QQuickPathArc *self, qreal value) {
  self->_radiusY = value;
}

//  reads the data member bool QQuickPathArc::_useLargeArc
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQuickPathArc12_useLargeArc(QQuickPathArc *self) {
  return self->_useLargeArc;
}

//  writes the data member bool QQuickPathArc::_useLargeArc
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuickPathArc12_useLargeArc(
    QQuickPathArc *self,
    bool value) {
  self->_useLargeArc = value;
}

//  reads the data member ArcDirection QQuickPathArc::_direction
extern "C" Q_DECL_EXPORT
QQuickPathArc::ArcDirection ritual_get_13QQuickPathArc10_direction(
    QQuickPathArc *self) {
  return self->_direction;
}

//  writes the data member ArcDirection QQuickPathArc::_direction
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuickPathArc10_direction(
    QQuickPathArc *self,
    QQuickPathArc::ArcDirection value) {
  self->_direction = value;
}

//  reads the data member qreal QQuickPathArc::_xAxisRotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_13QQuickPathArc14_xAxisRotation(QQuickPathArc *self) {
  return self->_xAxisRotation;
}

//  writes the data member qreal QQuickPathArc::_xAxisRotation
extern "C" Q_DECL_EXPORT
void ritual_set_13QQuickPathArc14_xAxisRotation(
    QQuickPathArc *self,
    qreal value) {
  self->_xAxisRotation = value;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
