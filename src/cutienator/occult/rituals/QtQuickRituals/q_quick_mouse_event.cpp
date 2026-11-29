//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>

//  const QMetaObject *QQuickMouseEvent::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQuickMouseEvent10metaObjectEv(
    const QQuickMouseEvent *self) {
  return self->metaObject();
}

//  void *QQuickMouseEvent::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQuickMouseEvent11qt_metacastEPKc(
    QQuickMouseEvent *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickMouseEvent::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQuickMouseEvent11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickMouseEvent *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickMouseEvent::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQuickMouseEvent2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickMouseEvent::tr(s, c, n));
}

//  void QQuickMouseEvent::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMouseEvent24qt_qmlMarker_uncreatableEv(
    QQuickMouseEvent *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickMouseEvent::QQuickMouseEvent()
extern "C" Q_DECL_EXPORT
QQuickMouseEvent *ritual_ZN16QQuickMouseEventC1Ev() {
  return new QQuickMouseEvent();
}

//  void QQuickMouseEvent::reset(qreal x, qreal y, Qt::MouseButton button,
//      Qt::MouseButtons buttons, Qt::KeyboardModifiers modifiers, bool
//      isClick, bool wasHeld, Qt::MouseEventFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMouseEvent5resetEddN2Qt11MouseButtonE6QFlagsIS1_ES2_INS0_16KeyboardModifierEEbbS2_INS0_14MouseEventFlagEE(
    QQuickMouseEvent *self,
    qreal x,
    qreal y,
    Qt::MouseButton button,
    int buttons,
    int modifiers,
    bool isClick,
    bool wasHeld,
    int flags) {
  self->reset(
      x,
      y,
      button,
      QFlags<Qt::MouseButton>::fromInt(buttons),
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers),
      isClick,
      wasHeld,
      QFlags<Qt::MouseEventFlag>::fromInt(flags));
}

//  qreal QQuickMouseEvent::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickMouseEvent1xEv(const QQuickMouseEvent *self) {
  return self->x();
}

//  qreal QQuickMouseEvent::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQuickMouseEvent1yEv(const QQuickMouseEvent *self) {
  return self->y();
}

//  int QQuickMouseEvent::button() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMouseEvent6buttonEv(const QQuickMouseEvent *self) {
  return self->button();
}

//  int QQuickMouseEvent::buttons() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMouseEvent7buttonsEv(const QQuickMouseEvent *self) {
  return self->buttons();
}

//  int QQuickMouseEvent::modifiers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMouseEvent9modifiersEv(const QQuickMouseEvent *self) {
  return self->modifiers();
}

#if QT_DEPRECATED_SINCE(6, 6)
//  int QQuickMouseEvent::source() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMouseEvent6sourceEv(const QQuickMouseEvent *self) {
  return self->source();
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  bool QQuickMouseEvent::wasHeld() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickMouseEvent7wasHeldEv(const QQuickMouseEvent *self) {
  return self->wasHeld();
}

//  bool QQuickMouseEvent::isClick() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQuickMouseEvent7isClickEv(const QQuickMouseEvent *self) {
  return self->isClick();
}

//  void QQuickMouseEvent::setX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMouseEvent4setXEd(QQuickMouseEvent *self, qreal x) {
  self->setX(x);
}

//  void QQuickMouseEvent::setY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMouseEvent4setYEd(QQuickMouseEvent *self, qreal y) {
  self->setY(y);
}

//  void QQuickMouseEvent::setPosition(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMouseEvent11setPositionERK7QPointF(
    QQuickMouseEvent *self,
    const QPointF *point) {
  self->setPosition(*point);
}

#if QT_DEPRECATED_SINCE(6, 6)
//  void QQuickMouseEvent::setSource(Qt::MouseEventSource s)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMouseEvent9setSourceEN2Qt16MouseEventSourceE(
    QQuickMouseEvent *self,
    Qt::MouseEventSource s) {
  self->setSource(s);
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  bool QQuickMouseEvent::isAccepted()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QQuickMouseEvent10isAcceptedEv(QQuickMouseEvent *self) {
  return self->isAccepted();
}

//  void QQuickMouseEvent::setAccepted(bool accepted)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQuickMouseEvent11setAcceptedEb(
    QQuickMouseEvent *self,
    bool accepted) {
  self->setAccepted(accepted);
}

//  int QQuickMouseEvent::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQuickMouseEvent5flagsEv(const QQuickMouseEvent *self) {
  return self->flags();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickMouseEvent::_x
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickMouseEvent2_x(QQuickMouseEvent *self) {
  return self->_x;
}

//  writes the data member qreal QQuickMouseEvent::_x
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent2_x(QQuickMouseEvent *self, qreal value) {
  self->_x = value;
}

//  reads the data member qreal QQuickMouseEvent::_y
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQuickMouseEvent2_y(QQuickMouseEvent *self) {
  return self->_y;
}

//  writes the data member qreal QQuickMouseEvent::_y
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent2_y(QQuickMouseEvent *self, qreal value) {
  self->_y = value;
}

//  reads the data member Qt::MouseButton QQuickMouseEvent::_button
extern "C" Q_DECL_EXPORT
Qt::MouseButton ritual_get_16QQuickMouseEvent7_button(
    QQuickMouseEvent *self) {
  return self->_button;
}

//  writes the data member Qt::MouseButton QQuickMouseEvent::_button
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent7_button(
    QQuickMouseEvent *self,
    Qt::MouseButton value) {
  self->_button = value;
}

//  reads the data member Qt::MouseButtons QQuickMouseEvent::_buttons
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuickMouseEvent8_buttons(QQuickMouseEvent *self) {
  return static_cast<int>(self->_buttons.toInt());
}

//  writes the data member Qt::MouseButtons QQuickMouseEvent::_buttons
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent8_buttons(
    QQuickMouseEvent *self,
    int value) {
  self->_buttons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member Qt::KeyboardModifiers QQuickMouseEvent::_modifiers
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuickMouseEvent10_modifiers(QQuickMouseEvent *self) {
  return static_cast<int>(self->_modifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers QQuickMouseEvent::_modifiers
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent10_modifiers(
    QQuickMouseEvent *self,
    int value) {
  self->_modifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

//  reads the data member Qt::MouseEventSource QQuickMouseEvent::_source
extern "C" Q_DECL_EXPORT
Qt::MouseEventSource ritual_get_16QQuickMouseEvent7_source(
    QQuickMouseEvent *self) {
  return self->_source;
}

//  writes the data member Qt::MouseEventSource QQuickMouseEvent::_source
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent7_source(
    QQuickMouseEvent *self,
    Qt::MouseEventSource value) {
  self->_source = value;
}

//  reads the data member bool QQuickMouseEvent::_wasHeld
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickMouseEvent8_wasHeld(QQuickMouseEvent *self) {
  return self->_wasHeld;
}

//  writes the data member bool QQuickMouseEvent::_wasHeld
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent8_wasHeld(
    QQuickMouseEvent *self,
    bool value) {
  self->_wasHeld = value;
}

//  reads the data member bool QQuickMouseEvent::_isClick
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickMouseEvent8_isClick(QQuickMouseEvent *self) {
  return self->_isClick;
}

//  writes the data member bool QQuickMouseEvent::_isClick
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent8_isClick(
    QQuickMouseEvent *self,
    bool value) {
  self->_isClick = value;
}

//  reads the data member bool QQuickMouseEvent::_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQuickMouseEvent9_accepted(QQuickMouseEvent *self) {
  return self->_accepted;
}

//  writes the data member bool QQuickMouseEvent::_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent9_accepted(
    QQuickMouseEvent *self,
    bool value) {
  self->_accepted = value;
}

//  reads the data member Qt::MouseEventFlags QQuickMouseEvent::_flags
extern "C" Q_DECL_EXPORT
int ritual_get_16QQuickMouseEvent6_flags(QQuickMouseEvent *self) {
  return static_cast<int>(self->_flags.toInt());
}

//  writes the data member Qt::MouseEventFlags QQuickMouseEvent::_flags
extern "C" Q_DECL_EXPORT
void ritual_set_16QQuickMouseEvent6_flags(
    QQuickMouseEvent *self,
    int value) {
  self->_flags = QFlags<Qt::MouseEventFlag>::fromInt(value);
}
