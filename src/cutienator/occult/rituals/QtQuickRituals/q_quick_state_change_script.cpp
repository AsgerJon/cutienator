//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickstatechangescript_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickstatechangescript_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickstate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/QtQml>
#include <QtQml/qqmlscriptstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickstate_p_p.h>
#include <QtQuick/private/qquickstate_p.h>
#include <QtQuick/private/qquickstategroup_p.h>
#include <QtQuick/private/qquickstatechangescript_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 73, as _ZN22QQuickStateActionEvent11mayOverrideEPS_
inline bool QQuickStateActionEvent::mayOverride(QQuickStateActionEvent *other)
{
    Q_UNUSED(other);
    return false;
}

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 55, as _ZN22QQuickStateActionEvent12isReversableEv
inline bool QQuickStateActionEvent::isReversable()
{
    return false;
}

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 69, as _ZN22QQuickStateActionEvent13clearBindingsEv
inline void QQuickStateActionEvent::clearBindings()
{
}

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 64, as _ZN22QQuickStateActionEvent15changesBindingsEv
inline bool QQuickStateActionEvent::changesBindings()
{
    return false;
}

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 60, as _ZN22QQuickStateActionEvent7reverseEv
inline void QQuickStateActionEvent::reverse()
{
}

//  from ../qtdeclarative/src/quick/util/qquickstate.cpp, line 47, as _ZN22QQuickStateActionEventD2Ev
inline QQuickStateActionEvent::~QQuickStateActionEvent()
{
}
//  -----------------------------------------------------------------------

//  A QQuickStateChangeScript that Python can take functions over in. Every QQuickStateChangeScript
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QQuickStateAction> * (*CuteQQuickStateChangeScriptCall0)(const void *, int *);
typedef int (*CuteQQuickStateChangeScriptCall1)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall2)(const void *, int *);
typedef bool (*CuteQQuickStateChangeScriptCall3)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall4)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall5)(const void *, int *);
typedef bool (*CuteQQuickStateChangeScriptCall6)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall7)(const void *, QQuickStateActionEvent *, int *);
typedef bool (*CuteQQuickStateChangeScriptCall8)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall9)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall10)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall11)(const void *, int *);
typedef bool (*CuteQQuickStateChangeScriptCall12)(const void *, int *);
typedef void (*CuteQQuickStateChangeScriptCall13)(const void *, int *);
typedef bool (*CuteQQuickStateChangeScriptCall14)(const void *, QQuickStateActionEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickStateChangeScriptCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickStateChangeScriptCall16)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStateChangeScriptCall17)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStateChangeScriptCall18)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStateChangeScriptCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStateChangeScriptCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStateChangeScriptCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickStateChangeScript : public QQuickStateChangeScript {
public:
  using QQuickStateChangeScript::QQuickStateChangeScript;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QQuickStateOperation7actionsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QQuickStateActionEvent4typeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent7executeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent12isReversableEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent7reverseEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent13saveOriginalsEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent9needsCopyEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent13copyOriginalsEPS_")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent12isRewindableEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent6rewindEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent17saveCurrentValuesEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent16saveTargetValuesEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent15changesBindingsEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent13clearBindingsEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickStateActionEvent11mayOverrideEPS_")) {
      taken[14] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  ActionList QQuickStateChangeScript::actions()
  QQuickStateOperation::ActionList actions() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall0 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall0>(taken[0]);
      const QList<QQuickStateAction> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickStateChangeScript::actions();
  }

  //  EventType QQuickStateChangeScript::type() const
  QQuickStateActionEvent::EventType type() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall1 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QQuickStateActionEvent::EventType>(cuteGiven);
    }
    return QQuickStateChangeScript::type();
  }

  //  void QQuickStateChangeScript::execute()
  void execute() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall2 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateChangeScript::execute();
  }

  //  bool QQuickStateActionEvent::isReversable()
  bool isReversable() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall3 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickStateActionEvent::isReversable();
  }

  //  void QQuickStateActionEvent::reverse()
  void reverse() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall4 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateActionEvent::reverse();
  }

  //  void QQuickStateActionEvent::saveOriginals()
  void saveOriginals() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall5 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateActionEvent::saveOriginals();
  }

  //  bool QQuickStateActionEvent::needsCopy()
  bool needsCopy() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall6 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickStateActionEvent::needsCopy();
  }

  //  void QQuickStateActionEvent::copyOriginals(QQuickStateActionEvent
  //      *a0)
  void copyOriginals(QQuickStateActionEvent *a0) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall7 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall7>(taken[7]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateActionEvent::copyOriginals(a0);
  }

  //  bool QQuickStateActionEvent::isRewindable()
  bool isRewindable() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall8 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickStateActionEvent::isRewindable();
  }

  //  void QQuickStateActionEvent::rewind()
  void rewind() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall9 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateActionEvent::rewind();
  }

  //  void QQuickStateActionEvent::saveCurrentValues()
  void saveCurrentValues() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall10 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateActionEvent::saveCurrentValues();
  }

  //  void QQuickStateActionEvent::saveTargetValues()
  void saveTargetValues() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall11 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateActionEvent::saveTargetValues();
  }

  //  bool QQuickStateActionEvent::changesBindings()
  bool changesBindings() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall12 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickStateActionEvent::changesBindings();
  }

  //  void QQuickStateActionEvent::clearBindings()
  void clearBindings() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall13 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickStateActionEvent::clearBindings();
  }

  //  bool QQuickStateActionEvent::mayOverride(QQuickStateActionEvent
  //      *other)
  bool mayOverride(QQuickStateActionEvent *other) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall14 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, other, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickStateActionEvent::mayOverride(other);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall15 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall16 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall17 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall18 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall19 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall20 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall20>(taken[20]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickStateChangeScriptCall21 cuteCall = reinterpret_cast<CuteQQuickStateChangeScriptCall21>(taken[21]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QQuickStateChangeScript::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QQuickStateChangeScript::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickStateChangeScript::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickStateChangeScript10metaObjectEv(
    const QQuickStateChangeScript *self) {
  return self->metaObject();
}

//  void *QQuickStateChangeScript::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickStateChangeScript11qt_metacastEPKc(
    QQuickStateChangeScript *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickStateChangeScript::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickStateChangeScript11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickStateChangeScript *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickStateChangeScript::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQuickStateChangeScript2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickStateChangeScript::tr(s, c, n));
}

//  QQuickStateChangeScriptPrivate *QQuickStateChangeScript::d_func()
extern "C" Q_DECL_EXPORT
QQuickStateChangeScriptPrivate *ritual_ZN23QQuickStateChangeScript6d_funcEv(
    QQuickStateChangeScript *self) {
  return self->d_func();
}

//  const QQuickStateChangeScriptPrivate *QQuickStateChangeScript::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickStateChangeScriptPrivate *ritual_ZNK23QQuickStateChangeScript6d_funcEv(
    const QQuickStateChangeScript *self) {
  return self->d_func();
}

//  QQuickStateChangeScript::QQuickStateChangeScript(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickStateChangeScript *ritual_ZN23QQuickStateChangeScriptC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickStateChangeScript(parent);
}

//  ActionList QQuickStateChangeScript::actions()
extern "C" Q_DECL_EXPORT
QList<QQuickStateAction> *ritual_ZN23QQuickStateChangeScript7actionsEv(
    QQuickStateChangeScript *self) {
  return new QList<QQuickStateAction>(self->actions());
}

//  EventType QQuickStateChangeScript::type() const
extern "C" Q_DECL_EXPORT
QQuickStateActionEvent::EventType ritual_ZNK23QQuickStateChangeScript4typeEv(
    const QQuickStateChangeScript *self) {
  return self->type();
}

//  QQmlScriptString QQuickStateChangeScript::script() const
extern "C" Q_DECL_EXPORT
QQmlScriptString *ritual_ZNK23QQuickStateChangeScript6scriptEv(
    const QQuickStateChangeScript *self) {
  return new QQmlScriptString(self->script());
}

//  void QQuickStateChangeScript::setScript(const QQmlScriptString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickStateChangeScript9setScriptERK16QQmlScriptString(
    QQuickStateChangeScript *self,
    const QQmlScriptString *a0) {
  self->setScript(*a0);
}

//  QString QQuickStateChangeScript::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK23QQuickStateChangeScript4nameEv(
    const QQuickStateChangeScript *self) {
  return new QString(self->name());
}

//  void QQuickStateChangeScript::setName(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickStateChangeScript7setNameERK7QString(
    QQuickStateChangeScript *self,
    const QString *a0) {
  self->setName(*a0);
}

//  void QQuickStateChangeScript::execute()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickStateChangeScript7executeEv(
    QQuickStateChangeScript *self) {
  self->execute();
}

//  QQuickStateChangeScript as the QQuickStateActionEvent it is built on
extern "C" Q_DECL_EXPORT
QQuickStateActionEvent *ritual_cast_QQuickStateChangeScript_QQuickStateActionEvent(
    QQuickStateChangeScript *self) {
  return static_cast<QQuickStateActionEvent *>(self);
}

//  a Python function taken by a CuteQQuickStateChangeScript, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickStateChangeScript(
    QQuickStateChangeScript *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickStateChangeScript *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickStateChangeScript, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickStateChangeScript() {
  return &QQuickStateChangeScript::staticMetaObject;
}

//  EventType QQuickStateChangeScript::type() const
extern "C" Q_DECL_EXPORT
QQuickStateActionEvent::EventType ritual_own_ZNK23QQuickStateChangeScript4typeEv(
    const QQuickStateChangeScript *self) {
  return self->QQuickStateChangeScript::type();
}

//  void QQuickStateChangeScript::execute()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQuickStateChangeScript7executeEv(
    QQuickStateChangeScript *self) {
  self->QQuickStateChangeScript::execute();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  ActionList QQuickStateChangeScript::actions()
extern "C" Q_DECL_EXPORT
QList<QQuickStateAction> *ritual_own_ZN23QQuickStateChangeScript7actionsEv(
    QQuickStateChangeScript *self) {
  return new QList<QQuickStateAction>(
      self->QQuickStateChangeScript::actions());
}
