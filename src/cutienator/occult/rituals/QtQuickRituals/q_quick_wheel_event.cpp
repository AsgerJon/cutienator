//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(wheelevent)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>

//  const QMetaObject *QQuickWheelEvent::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQuickWheelEvent10metaObjectEv(
    const QQuickWheelEvent *self) {
  return self->metaObject();
}

//  void *QQuickWheelEvent::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQuickWheelEvent11qt_metacastEPKc(
    QQuickWheelEvent *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickWheelEvent::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQuickWheelEvent11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickWheelEvent *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickWheelEvent::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQuickWheelEvent2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickWheelEvent::tr(s, c, n));
}

//  void QQuickWheelEvent::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickWheelEvent24qt_qmlMarker_uncreatableEv(
    QQuickWheelEvent *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickWheelEvent::QQuickWheelEvent()
extern "C" Q_DECL_EXPORT
QQuickWheelEvent *ritual_ZN16QQuickWheelEventC1Ev() {
  return new QQuickWheelEvent();
}

//  void QQuickWheelEvent::reset(const QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickWheelEvent5resetEPK11QWheelEvent(
    QQuickWheelEvent *self,
    const QWheelEvent *event) {
  self->reset(event);
}

//  const QPointingDevice *QQuickWheelEvent::pointingDevice() const
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_ZNK16QQuickWheelEvent14pointingDeviceEv(
    const QQuickWheelEvent *self) {
  return self->pointingDevice();
}

//  qreal QQuickWheelEvent::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickWheelEvent1xEv(const QQuickWheelEvent *self) {
  return self->x();
}

//  qreal QQuickWheelEvent::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickWheelEvent1yEv(const QQuickWheelEvent *self) {
  return self->y();
}

//  QPoint QQuickWheelEvent::angleDelta() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK16QQuickWheelEvent10angleDeltaEv(
    const QQuickWheelEvent *self) {
  return new QPoint(self->angleDelta());
}

//  QPoint QQuickWheelEvent::pixelDelta() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK16QQuickWheelEvent10pixelDeltaEv(
    const QQuickWheelEvent *self) {
  return new QPoint(self->pixelDelta());
}

//  int QQuickWheelEvent::buttons() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickWheelEvent7buttonsEv(const QQuickWheelEvent *self) {
  return self->buttons();
}

//  int QQuickWheelEvent::modifiers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickWheelEvent9modifiersEv(const QQuickWheelEvent *self) {
  return self->modifiers();
}

//  Qt::ScrollPhase QQuickWheelEvent::phase() const
extern "C" Q_DECL_EXPORT
Qt::ScrollPhase ritual_ZNK16QQuickWheelEvent5phaseEv(
    const QQuickWheelEvent *self) {
  return self->phase();
}

//  bool QQuickWheelEvent::inverted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickWheelEvent8invertedEv(const QQuickWheelEvent *self) {
  return self->inverted();
}

//  bool QQuickWheelEvent::isAccepted()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QQuickWheelEvent10isAcceptedEv(QQuickWheelEvent *self) {
  return self->isAccepted();
}

//  void QQuickWheelEvent::setAccepted(bool accepted)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickWheelEvent11setAcceptedEb(
    QQuickWheelEvent *self,
    bool accepted) {
  self->setAccepted(accepted);
}

#endif  // QT_CONFIG(wheelevent)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(wheelevent)

//  reads the data member const QPointingDevice * QQuickWheelEvent::_device
extern "C" Q_DECL_EXPORT
const QPointingDevice *ritual_get_16QQuickWheelEvent7_device(
    QQuickWheelEvent *self) {
  return self->_device;
}

//  writes the data member const QPointingDevice * QQuickWheelEvent::_device
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent7_device(
    QQuickWheelEvent *self,
    const QPointingDevice *value) {
  self->_device = value;
}

//  reads the data member qreal QQuickWheelEvent::_x
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickWheelEvent2_x(QQuickWheelEvent *self) {
  return self->_x;
}

//  writes the data member qreal QQuickWheelEvent::_x
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent2_x(QQuickWheelEvent *self, qreal value) {
  self->_x = value;
}

//  reads the data member qreal QQuickWheelEvent::_y
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickWheelEvent2_y(QQuickWheelEvent *self) {
  return self->_y;
}

//  writes the data member qreal QQuickWheelEvent::_y
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent2_y(QQuickWheelEvent *self, qreal value) {
  self->_y = value;
}

//  reads the data member QPoint QQuickWheelEvent::_angleDelta
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_16QQuickWheelEvent11_angleDelta(QQuickWheelEvent *self) {
  return &self->_angleDelta;
}

//  writes the data member QPoint QQuickWheelEvent::_angleDelta
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent11_angleDelta(
    QQuickWheelEvent *self,
    const QPoint *value) {
  self->_angleDelta = *value;
}

//  reads the data member QPoint QQuickWheelEvent::_pixelDelta
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_16QQuickWheelEvent11_pixelDelta(QQuickWheelEvent *self) {
  return &self->_pixelDelta;
}

//  writes the data member QPoint QQuickWheelEvent::_pixelDelta
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent11_pixelDelta(
    QQuickWheelEvent *self,
    const QPoint *value) {
  self->_pixelDelta = *value;
}

//  reads the data member Qt::MouseButtons QQuickWheelEvent::_buttons
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuickWheelEvent8_buttons(QQuickWheelEvent *self) {
  return static_cast<int>(self->_buttons.toInt());
}

//  writes the data member Qt::MouseButtons QQuickWheelEvent::_buttons
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent8_buttons(
    QQuickWheelEvent *self,
    int value) {
  self->_buttons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member Qt::KeyboardModifiers QQuickWheelEvent::_modifiers
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuickWheelEvent10_modifiers(QQuickWheelEvent *self) {
  return static_cast<int>(self->_modifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers QQuickWheelEvent::_modifiers
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent10_modifiers(
    QQuickWheelEvent *self,
    int value) {
  self->_modifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

//  reads the data member Qt::ScrollPhase QQuickWheelEvent::_phase
extern "C" Q_DECL_EXPORT
Qt::ScrollPhase ritual_get_16QQuickWheelEvent6_phase(
    QQuickWheelEvent *self) {
  return self->_phase;
}

//  writes the data member Qt::ScrollPhase QQuickWheelEvent::_phase
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent6_phase(
    QQuickWheelEvent *self,
    Qt::ScrollPhase value) {
  self->_phase = value;
}

//  reads the data member bool QQuickWheelEvent::_inverted
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickWheelEvent9_inverted(QQuickWheelEvent *self) {
  return self->_inverted;
}

//  writes the data member bool QQuickWheelEvent::_inverted
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent9_inverted(
    QQuickWheelEvent *self,
    bool value) {
  self->_inverted = value;
}

//  reads the data member bool QQuickWheelEvent::_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickWheelEvent9_accepted(QQuickWheelEvent *self) {
  return self->_accepted;
}

//  writes the data member bool QQuickWheelEvent::_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickWheelEvent9_accepted(
    QQuickWheelEvent *self,
    bool value) {
  self->_accepted = value;
}

#endif  // QT_CONFIG(wheelevent)
