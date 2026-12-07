//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpointerhandler_p_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: added by hand, instances of templates of
//  the class: 1. Kept as it is when the generator runs again.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpointerhandler_p.h>
#include <QtQuick/private/qquickpointerhandler_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qvectornd.h>
#include <QtGui/qeventpoint.h>
#include <cstring>
#include <QtGui/QGuiApplication>
#include <QtGui/qstylehints.h>

//  A QQuickPointerHandlerPrivate that Python can take functions over in. Every QQuickPointerHandlerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickPointerHandlerPrivateCall0)(const void *, QQuickItem *, QQuickItem *, int *);
typedef void (*CuteQQuickPointerHandlerPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPointerHandlerPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickPointerHandlerPrivate : public QQuickPointerHandlerPrivate {
public:
  using QQuickPointerHandlerPrivate::QQuickPointerHandlerPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItemS1_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
  //      QQuickItem *a1)
  void onParentChanged(QQuickItem *a0, QQuickItem *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickPointerHandlerPrivateCall0 call = reinterpret_cast<CuteQQuickPointerHandlerPrivateCall0>(taken[0]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onParentChanged(a0, a1);
  }

  //  void QQuickPointerHandlerPrivate::onEnabledChanged()
  void onEnabledChanged() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickPointerHandlerPrivateCall1 call = reinterpret_cast<CuteQQuickPointerHandlerPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandlerPrivate::onEnabledChanged();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickPointerHandlerPrivateCall2 call = reinterpret_cast<CuteQQuickPointerHandlerPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickPointerHandler *QQuickPointerHandlerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPointerHandler *ritual_ZN27QQuickPointerHandlerPrivate6q_funcEv(
    QQuickPointerHandlerPrivate *self) {
  return self->q_func();
}

//  const QQuickPointerHandler *QQuickPointerHandlerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPointerHandler *ritual_ZNK27QQuickPointerHandlerPrivate6q_funcEv(
    const QQuickPointerHandlerPrivate *self) {
  return self->q_func();
}

//  QQuickPointerHandlerPrivate
//      *QQuickPointerHandlerPrivate::get(QQuickPointerHandler *q)
extern "C" Q_DECL_EXPORT
QQuickPointerHandlerPrivate *ritual_ZN27QQuickPointerHandlerPrivate3getEP20QQuickPointerHandler(
    QQuickPointerHandler *q) {
  return QQuickPointerHandlerPrivate::get(q);
}

//  const QQuickPointerHandlerPrivate *QQuickPointerHandlerPrivate::get(const
//      QQuickPointerHandler *q)
extern "C" Q_DECL_EXPORT
const QQuickPointerHandlerPrivate *ritual_ZN27QQuickPointerHandlerPrivate3getEPK20QQuickPointerHandler(
    const QQuickPointerHandler *q) {
  return QQuickPointerHandlerPrivate::get(q);
}

//  QQuickPointerHandlerPrivate::QQuickPointerHandlerPrivate()
extern "C" Q_DECL_EXPORT
QQuickPointerHandlerPrivate *ritual_ZN27QQuickPointerHandlerPrivateC1Ev() {
  return new CuteQQuickPointerHandlerPrivate();
}

//  bool QQuickPointerHandlerPrivate::dragOverThreshold(QVector2D delta)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQuickPointerHandlerPrivate17dragOverThresholdE9QVector2D(
    const QQuickPointerHandlerPrivate *self,
    const QVector2D *delta) {
  return self->dragOverThreshold(*delta);
}

//  bool QQuickPointerHandlerPrivate::dragOverThreshold(const QEventPoint
//      &point) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQuickPointerHandlerPrivate17dragOverThresholdERK11QEventPoint(
    const QQuickPointerHandlerPrivate *self,
    const QEventPoint *point) {
  return self->dragOverThreshold(*point);
}

//  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
//      QQuickItem *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItemS1_(
    QQuickPointerHandlerPrivate *self,
    QQuickItem *a0,
    QQuickItem *a1) {
  self->onParentChanged(a0, a1);
}

//  void QQuickPointerHandlerPrivate::onEnabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv(
    QQuickPointerHandlerPrivate *self) {
  self->onEnabledChanged();
}

//  QList<QObject *>
//      &QQuickPointerHandlerPrivate::deviceDeliveryTargets(const
//      QInputDevice *device)
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_ZN27QQuickPointerHandlerPrivate21deviceDeliveryTargetsEPK12QInputDevice(
    const QInputDevice *device) {
  return &(QQuickPointerHandlerPrivate::deviceDeliveryTargets(device));
}

//  a Python function taken by a CuteQQuickPointerHandlerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPointerHandlerPrivate(
    QQuickPointerHandlerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPointerHandlerPrivate *>(self)->take(key, call);
}

//  void QQuickPointerHandlerPrivate::onParentChanged(QQuickItem *a0,
//      QQuickItem *a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickPointerHandlerPrivate15onParentChangedEP10QQuickItemS1_(
    QQuickPointerHandlerPrivate *self,
    QQuickItem *a0,
    QQuickItem *a1) {
  self->QQuickPointerHandlerPrivate::onParentChanged(a0, a1);
}

//  void QQuickPointerHandlerPrivate::onEnabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QQuickPointerHandlerPrivate16onEnabledChangedEv(
    QQuickPointerHandlerPrivate *self) {
  self->QQuickPointerHandlerPrivate::onEnabledChanged();
}

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because the template is defined in Qt's .cpp and
//  Qt's library carries no instance of it under a name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  from ../qtdeclarative/src/quick/handlers/qquickpointerhandler.cpp,
//  line 937
template <typename TEventPoint>
bool QQuickPointerHandlerPrivate::dragOverThreshold(qreal d, Qt::Axis axis, const TEventPoint &p) const
{
    Q_Q(const QQuickPointerHandler);
    QStyleHints *styleHints = qApp->styleHints();
    bool overThreshold = qAbs(d) > q->dragThreshold();
    const bool dragVelocityLimitAvailable = (styleHints->startDragVelocity() > 0);
    if (!overThreshold && dragVelocityLimitAvailable) {
        qreal velocity = qreal(axis == Qt::XAxis ? p.velocity().x() : p.velocity().y());
        overThreshold |= qAbs(velocity) > styleHints->startDragVelocity();
    }
    return overThreshold;
}
//  -----------------------------------------------------------------------

//  bool QQuickPointerHandlerPrivate::dragOverThreshold<QEventPoint>(qreal d,
//      Qt::Axis axis, const QEventPoint &p) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QQuickPointerHandlerPrivate17dragOverThresholdI11QEventPointEEbdN2Qt4AxisERKT_(
    const QQuickPointerHandlerPrivate *self,
    double d,
    int axis,
    const QEventPoint *p) {
  return self->dragOverThreshold<QEventPoint>(
      d, static_cast<Qt::Axis>(axis), *p);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPointerEvent *
//      QQuickPointerHandlerPrivate::currentEvent
extern "C" Q_DECL_EXPORT
QPointerEvent *ritual_get_27QQuickPointerHandlerPrivate12currentEvent(
    QQuickPointerHandlerPrivate *self) {
  return self->currentEvent;
}

//  writes the data member QPointerEvent *
//      QQuickPointerHandlerPrivate::currentEvent
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate12currentEvent(
    QQuickPointerHandlerPrivate *self,
    QPointerEvent *value) {
  self->currentEvent = value;
}

//  reads the data member QQuickItem * QQuickPointerHandlerPrivate::target
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_27QQuickPointerHandlerPrivate6target(
    QQuickPointerHandlerPrivate *self) {
  return self->target;
}

//  writes the data member QQuickItem * QQuickPointerHandlerPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate6target(
    QQuickPointerHandlerPrivate *self,
    QQuickItem *value) {
  self->target = value;
}

//  reads the data member qreal QQuickPointerHandlerPrivate::m_margin
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickPointerHandlerPrivate8m_margin(
    QQuickPointerHandlerPrivate *self) {
  return self->m_margin;
}

//  writes the data member qreal QQuickPointerHandlerPrivate::m_margin
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate8m_margin(
    QQuickPointerHandlerPrivate *self,
    qreal value) {
  self->m_margin = value;
}

//  reads the data member quint64 QQuickPointerHandlerPrivate::lastEventTime
extern "C" Q_DECL_EXPORT
quint64 ritual_get_27QQuickPointerHandlerPrivate13lastEventTime(
    QQuickPointerHandlerPrivate *self) {
  return self->lastEventTime;
}

//  writes the data member quint64 QQuickPointerHandlerPrivate::lastEventTime
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate13lastEventTime(
    QQuickPointerHandlerPrivate *self,
    quint64 value) {
  self->lastEventTime = value;
}

//  reads the data member qint16 QQuickPointerHandlerPrivate::dragThreshold
extern "C" Q_DECL_EXPORT
qint16 ritual_get_27QQuickPointerHandlerPrivate13dragThreshold(
    QQuickPointerHandlerPrivate *self) {
  return self->dragThreshold;
}

//  writes the data member qint16 QQuickPointerHandlerPrivate::dragThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate13dragThreshold(
    QQuickPointerHandlerPrivate *self,
    qint16 value) {
  self->dragThreshold = value;
}

//  reads the data member uint8_t
//      QQuickPointerHandlerPrivate::grabPermissions
extern "C" Q_DECL_EXPORT
uint8_t ritual_get_27QQuickPointerHandlerPrivate15grabPermissions(
    QQuickPointerHandlerPrivate *self) {
  return self->grabPermissions;
}

//  writes the data member uint8_t
//      QQuickPointerHandlerPrivate::grabPermissions
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate15grabPermissions(
    QQuickPointerHandlerPrivate *self,
    uint8_t value) {
  self->grabPermissions = value;
}

//  reads the data member Qt::CursorShape
//      QQuickPointerHandlerPrivate::cursorShape
extern "C" Q_DECL_EXPORT
Qt::CursorShape ritual_get_27QQuickPointerHandlerPrivate11cursorShape(
    QQuickPointerHandlerPrivate *self) {
  return self->cursorShape;
}

//  writes the data member Qt::CursorShape
//      QQuickPointerHandlerPrivate::cursorShape
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate11cursorShape(
    QQuickPointerHandlerPrivate *self,
    Qt::CursorShape value) {
  self->cursorShape = value;
}

//  reads the data member bool QQuickPointerHandlerPrivate::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickPointerHandlerPrivate7enabled(
    QQuickPointerHandlerPrivate *self) {
  return self->enabled;
}

//  writes the data member bool QQuickPointerHandlerPrivate::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate7enabled(
    QQuickPointerHandlerPrivate *self,
    bool value) {
  self->enabled = value;
}

//  reads the data member bool QQuickPointerHandlerPrivate::active
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickPointerHandlerPrivate6active(
    QQuickPointerHandlerPrivate *self) {
  return self->active;
}

//  writes the data member bool QQuickPointerHandlerPrivate::active
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate6active(
    QQuickPointerHandlerPrivate *self,
    bool value) {
  self->active = value;
}

//  reads the data member bool
//      QQuickPointerHandlerPrivate::targetExplicitlySet
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickPointerHandlerPrivate19targetExplicitlySet(
    QQuickPointerHandlerPrivate *self) {
  return self->targetExplicitlySet;
}

//  writes the data member bool
//      QQuickPointerHandlerPrivate::targetExplicitlySet
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate19targetExplicitlySet(
    QQuickPointerHandlerPrivate *self,
    bool value) {
  self->targetExplicitlySet = value;
}

//  reads the data member bool QQuickPointerHandlerPrivate::hadKeepMouseGrab
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickPointerHandlerPrivate16hadKeepMouseGrab(
    QQuickPointerHandlerPrivate *self) {
  return self->hadKeepMouseGrab;
}

//  writes the data member bool QQuickPointerHandlerPrivate::hadKeepMouseGrab
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate16hadKeepMouseGrab(
    QQuickPointerHandlerPrivate *self,
    bool value) {
  self->hadKeepMouseGrab = value;
}

//  reads the data member bool QQuickPointerHandlerPrivate::hadKeepTouchGrab
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickPointerHandlerPrivate16hadKeepTouchGrab(
    QQuickPointerHandlerPrivate *self) {
  return self->hadKeepTouchGrab;
}

//  writes the data member bool QQuickPointerHandlerPrivate::hadKeepTouchGrab
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate16hadKeepTouchGrab(
    QQuickPointerHandlerPrivate *self,
    bool value) {
  self->hadKeepTouchGrab = value;
}

//  reads the data member bool QQuickPointerHandlerPrivate::cursorSet
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickPointerHandlerPrivate9cursorSet(
    QQuickPointerHandlerPrivate *self) {
  return self->cursorSet;
}

//  writes the data member bool QQuickPointerHandlerPrivate::cursorSet
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate9cursorSet(
    QQuickPointerHandlerPrivate *self,
    bool value) {
  self->cursorSet = value;
}

//  reads the data member bool QQuickPointerHandlerPrivate::cursorDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickPointerHandlerPrivate11cursorDirty(
    QQuickPointerHandlerPrivate *self) {
  return self->cursorDirty;
}

//  writes the data member bool QQuickPointerHandlerPrivate::cursorDirty
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickPointerHandlerPrivate11cursorDirty(
    QQuickPointerHandlerPrivate *self,
    bool value) {
  self->cursorDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickPointerHandlerPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPointerHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPointerHandlerPrivate>());
}
