//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmacgesturerecognizer_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30: moc's output for QMacPanGestureRecognizer
//  is pasted in, as Qt's library for macOS exports nothing of the class (its
//  staticMetaObject and table of virtual functions included). Kept as it is
//  when the generator runs again.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if defined(Q_OS_MACOS)
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qmacgesturerecognizer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmacgesturerecognizer_p.h>
#include <QtWidgets/qgesture.h>
#include <QtWidgets/private/qgesture_p.h>
#include <QtGui/qevent.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qdebug.h>
#include <QtCore/qcoreapplication.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/kernel/qmacgesturerecognizer.cpp, line 133, as _ZN24QMacPanGestureRecognizerC1Ev
#if !defined(QT_NO_GESTURES)
inline QMacPanGestureRecognizer::QMacPanGestureRecognizer() : _panCanceled(true)
{
}
#endif  // !defined(QT_NO_GESTURES)

//  from src/widgets/kernel/qmacgesturerecognizer.cpp, line 137, as _ZN24QMacPanGestureRecognizer6createEP7QObject
#if !defined(QT_NO_GESTURES)
inline QGesture *QMacPanGestureRecognizer::create(QObject *target)
{
    if (!target)
        return new QPanGesture;

    if (QWidget *w = qobject_cast<QWidget *>(target)) {
        w->setAttribute(Qt::WA_AcceptTouchEvents);
        w->setAttribute(Qt::WA_TouchPadAcceptSingleTouchEvents);
        return new QPanGesture;
    }
    return nullptr;
}
#endif  // !defined(QT_NO_GESTURES)

//  from src/widgets/kernel/qmacgesturerecognizer.cpp, line 160, as _ZN24QMacPanGestureRecognizer9recognizeEP8QGestureP7QObjectP6QEvent
#if !defined(QT_NO_GESTURES)
inline QGestureRecognizer::Result
QMacPanGestureRecognizer::recognize(QGesture *gesture, QObject *target, QEvent *event)
{
    const int panBeginDelay = 300;
    const int panBeginRadius = 3;

    QPanGesture *g = static_cast<QPanGesture *>(gesture);

    switch (event->type()) {
    case QEvent::TouchBegin: {
        const QTouchEvent *ev = static_cast<const QTouchEvent*>(event);
        if (ev->points().size() == 1) {
            reset(gesture);
            _startPos = QCursor::pos();
            _target = target;
            _panTimer.start(panBeginDelay, this);
            _panCanceled = false;
            return QGestureRecognizer::MayBeGesture;
        }
        break;}
    case QEvent::TouchEnd: {
        if (_panCanceled)
            break;

        const QTouchEvent *ev = static_cast<const QTouchEvent*>(event);
        if (ev->points().size() == 1)
            return QGestureRecognizer::FinishGesture;
        break;}
    case QEvent::TouchUpdate: {
        if (_panCanceled)
            break;

        const QTouchEvent *ev = static_cast<const QTouchEvent*>(event);
        if (ev->points().size() == 1) {
            if (_panTimer.isActive()) {
                // INVARIANT: Still in maybeGesture. Check if the user
                // moved his finger so much that it makes sense to cancel the pan:
                const QPointF p = QCursor::pos();
                if ((p - _startPos).manhattanLength() > panBeginRadius) {
                    _panCanceled = true;
                    _panTimer.stop();
                    return QGestureRecognizer::CancelGesture;
                }
            } else {
                const QPointF p = QCursor::pos();
                const QPointF posOffset = p - _startPos;
                g->setLastOffset(g->offset());
                g->setOffset(QPointF(posOffset.x(), posOffset.y()));
                g->setHotSpot(_startPos);
                return QGestureRecognizer::TriggerGesture;
            }
        } else if (_panTimer.isActive()) {
            // I only want to cancel the pan if the user is pressing
            // more than one finger, and the pan hasn't started yet:
            _panCanceled = true;
            _panTimer.stop();
            return QGestureRecognizer::CancelGesture;
        }
        break;}
    case QEvent::Timer: {
        QTimerEvent *ev = static_cast<QTimerEvent *>(event);
        if (ev->timerId() == _panTimer.timerId()) {
            if (_panCanceled)
                break;
            // Begin new pan session!
            _startPos = QCursor::pos();
            g->setHotSpot(_startPos);
            return QGestureRecognizer::TriggerGesture | QGestureRecognizer::ConsumeEventHint;
        }
        break; }
    default:
        break;
    }

    return QGestureRecognizer::Ignore;
}
#endif  // !defined(QT_NO_GESTURES)

//  from src/widgets/kernel/qmacgesturerecognizer.cpp, line 237, as _ZN24QMacPanGestureRecognizer5resetEP8QGesture
#if !defined(QT_NO_GESTURES)
inline void QMacPanGestureRecognizer::reset(QGesture *gesture)
{
    QPanGesture *g = static_cast<QPanGesture *>(gesture);
    _startPos = QPointF();
    _panCanceled = true;
    _panTimer.stop();
    g->setOffset(QPointF(0, 0));
    g->setLastOffset(QPointF(0, 0));
    g->setAcceleration(qreal(1));
    QGestureRecognizer::reset(gesture);
}
#endif  // !defined(QT_NO_GESTURES)

//  from src/widgets/kernel/qmacgesturerecognizer.cpp, line 150, as _ZN24QMacPanGestureRecognizer10timerEventEP11QTimerEvent
#if !defined(QT_NO_GESTURES)
inline void QMacPanGestureRecognizer::timerEvent(QTimerEvent *ev)
{
    if (ev->timerId() == _panTimer.timerId()) {
        if (_panTimer.isActive())
           _panTimer.stop();
        if (_target)
            QCoreApplication::sendEvent(_target, ev);
    }
}
#endif  // !defined(QT_NO_GESTURES)

//  moc of Qt 6.12.0, for qmacgesturerecognizer_p.h, taken by hand on
//  2026-11-30: Qt's library for macOS exports nothing of this class, its
//  staticMetaObject included, and the class's table of virtual functions
//  goes where its metaObject is defined. A copy of a meta-object is a
//  second one: 'qobject_cast' between it and Qt's own does not match.
/****************************************************************************
** Meta object code from reading C++ file 'qmacgesturerecognizer_p.h'
**
** Created by: The Qt Meta Object Compiler version 69 (Qt 6.12.0)
**
** WARNING! All changes made in this file will be lost!
*****************************************************************************/

#include <QtWidgets/private/qmacgesturerecognizer_p.h>
#include <QtCore/qmetatype.h>

#include <QtCore/qtmochelpers.h>

#include <memory>


#include <QtCore/qxptype_traits.h>
#if !defined(Q_MOC_OUTPUT_REVISION)
#error "The header file 'qmacgesturerecognizer_p.h' doesn't include <QObject>."
#elif Q_MOC_OUTPUT_REVISION != 69
#error "This file was generated using the moc from 6.12.0. It"
#error "cannot be used with the include files from this version of Qt."
#error "(The moc has changed too much.)"
#endif

#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN24QMacPanGestureRecognizerE_t {};
} // unnamed namespace

template <> constexpr inline auto QMacPanGestureRecognizer::qt_create_metaobjectdata<qt_meta_tag_ZN24QMacPanGestureRecognizerE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QMacPanGestureRecognizer"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QMacPanGestureRecognizer, qt_meta_tag_ZN24QMacPanGestureRecognizerE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QMacPanGestureRecognizer::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QMacPanGestureRecognizerE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QMacPanGestureRecognizerE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN24QMacPanGestureRecognizerE_t>.metaTypes,
    nullptr
} };

void QMacPanGestureRecognizer::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QMacPanGestureRecognizer *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QMacPanGestureRecognizer::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QMacPanGestureRecognizer::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN24QMacPanGestureRecognizerE_t>.strings))
        return static_cast<void*>(this);
    if (!strcmp(_clname, "QGestureRecognizer"))
        return static_cast< QGestureRecognizer*>(this);
    return QObject::qt_metacast(_clname);
}

int QMacPanGestureRecognizer::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP
//  -----------------------------------------------------------------------

//  Only a class built on QMacPanGestureRecognizer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQMacPanGestureRecognizer : QMacPanGestureRecognizer {
  using QMacPanGestureRecognizer::timerEvent;
};

//  const QMetaObject *QMacPanGestureRecognizer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QMacPanGestureRecognizer10metaObjectEv(
    const QMacPanGestureRecognizer *self) {
  return self->metaObject();
}

//  void *QMacPanGestureRecognizer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QMacPanGestureRecognizer11qt_metacastEPKc(
    QMacPanGestureRecognizer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMacPanGestureRecognizer::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QMacPanGestureRecognizer11qt_metacallEN11QMetaObject4CallEiPPv(
    QMacPanGestureRecognizer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMacPanGestureRecognizer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QMacPanGestureRecognizer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QMacPanGestureRecognizer::tr(s, c, n));
}

//  QMacPanGestureRecognizer::QMacPanGestureRecognizer()
extern "C" Q_DECL_EXPORT
QMacPanGestureRecognizer *ritual_ZN24QMacPanGestureRecognizerC1Ev() {
  return new QMacPanGestureRecognizer();
}

//  QGesture *QMacPanGestureRecognizer::create(QObject *target)
extern "C" Q_DECL_EXPORT
QGesture *ritual_ZN24QMacPanGestureRecognizer6createEP7QObject(
    QMacPanGestureRecognizer *self,
    QObject *target) {
  return self->create(target);
}

//  QGestureRecognizer::Result QMacPanGestureRecognizer::recognize(QGesture
//      *gesture, QObject *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QMacPanGestureRecognizer9recognizeEP8QGestureP7QObjectP6QEvent(
    QMacPanGestureRecognizer *self,
    QGesture *gesture,
    QObject *watched,
    QEvent *event) {
  return static_cast<int>(self->recognize(gesture, watched, event).toInt());
}

//  void QMacPanGestureRecognizer::reset(QGesture *gesture)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QMacPanGestureRecognizer5resetEP8QGesture(
    QMacPanGestureRecognizer *self,
    QGesture *gesture) {
  self->reset(gesture);
}

//  void QMacPanGestureRecognizer::timerEvent(QTimerEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QMacPanGestureRecognizer10timerEventEP11QTimerEvent(
    QMacPanGestureRecognizer *self,
    QTimerEvent *ev) {
  self->timerEvent(ev);
}

//  QMacPanGestureRecognizer as the QGestureRecognizer it is built on
extern "C" Q_DECL_EXPORT
QGestureRecognizer *ritual_cast_QMacPanGestureRecognizer_QGestureRecognizer(
    QMacPanGestureRecognizer *self) {
  return static_cast<QGestureRecognizer *>(self);
}

//  QGesture *QMacPanGestureRecognizer::create(QObject *target)
extern "C" Q_DECL_EXPORT
QGesture *ritual_own_ZN24QMacPanGestureRecognizer6createEP7QObject(
    QMacPanGestureRecognizer *self,
    QObject *target) {
  return self->QMacPanGestureRecognizer::create(target);
}

//  QGestureRecognizer::Result QMacPanGestureRecognizer::recognize(QGesture
//      *gesture, QObject *watched, QEvent *event)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN24QMacPanGestureRecognizer9recognizeEP8QGestureP7QObjectP6QEvent(
    QMacPanGestureRecognizer *self,
    QGesture *gesture,
    QObject *watched,
    QEvent *event) {
  return static_cast<int>(
      self->QMacPanGestureRecognizer::recognize(
          gesture,
          watched,
          event).toInt());
}

//  void QMacPanGestureRecognizer::reset(QGesture *gesture)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QMacPanGestureRecognizer5resetEP8QGesture(
    QMacPanGestureRecognizer *self,
    QGesture *gesture) {
  self->QMacPanGestureRecognizer::reset(gesture);
}

//  void QMacPanGestureRecognizer::timerEvent(QTimerEvent *ev)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QMacPanGestureRecognizer10timerEventEP11QTimerEvent(
    QMacPanGestureRecognizer *self,
    QTimerEvent *ev) {
  static_cast<OwnQMacPanGestureRecognizer *>(self)->OwnQMacPanGestureRecognizer::timerEvent(
      ev);
}

#endif  // !defined(QT_NO_GESTURES)
#endif  // defined(Q_OS_MACOS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS)
#if !defined(QT_NO_GESTURES)
#include <QtCore/qpoint.h>

//  reads the data member QPointF QMacPanGestureRecognizer::_startPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_24QMacPanGestureRecognizer9_startPos(
    QMacPanGestureRecognizer *self) {
  return &self->_startPos;
}

//  writes the data member QPointF QMacPanGestureRecognizer::_startPos
extern "C" Q_DECL_EXPORT
void ritual_set_24QMacPanGestureRecognizer9_startPos(
    QMacPanGestureRecognizer *self,
    const QPointF *value) {
  self->_startPos = *value;
}

//  reads the data member bool QMacPanGestureRecognizer::_panCanceled
extern "C" Q_DECL_EXPORT
bool ritual_get_24QMacPanGestureRecognizer12_panCanceled(
    QMacPanGestureRecognizer *self) {
  return self->_panCanceled;
}

//  writes the data member bool QMacPanGestureRecognizer::_panCanceled
extern "C" Q_DECL_EXPORT
void ritual_set_24QMacPanGestureRecognizer12_panCanceled(
    QMacPanGestureRecognizer *self,
    bool value) {
  self->_panCanceled = value;
}

#endif  // !defined(QT_NO_GESTURES)
#endif  // defined(Q_OS_MACOS)
