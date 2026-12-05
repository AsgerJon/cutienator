//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapecurverenderer_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapecurverenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapecurverenderer_p.h>
#include <QtQuickShapes/private/qquickshapecurverenderer_p_p.h>
#if QT_CONFIG(thread)
#include <QtCore/qthreadpool.h>
#endif
#include <QtGui/qvector2d.h>
#include <QtGui/qvector4d.h>
#include <QtGui/private/qtriangulator_p.h>
#include <QtGui/private/qtriangulatingstroker_p.h>
#include <QtGui/private/qrhi_p.h>
#include <QtQuick/private/qsgcurvefillnode_p.h>
#include <QtQuick/private/qsgcurvestrokenode_p.h>
#include <QtQuick/private/qquadpath_p.h>
#include <QtQuick/private/qsgcurveprocessor_p.h>
#include <QtQuick/qsgmaterial.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickshapes/qquickshapecurverenderer.cpp, line 485, as _ZN24QQuickShapeCurveRunnable3runEv
inline void QQuickShapeCurveRunnable::run()
{
    QQuickShapeCurveRenderer::processPath(&pathData);
    emit done(this);
}
//  -----------------------------------------------------------------------

//  A QQuickShapeCurveRunnable that Python can take functions over in. Every QQuickShapeCurveRunnable
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickShapeCurveRunnableCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickShapeCurveRunnableCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickShapeCurveRunnableCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeCurveRunnableCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeCurveRunnableCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeCurveRunnableCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeCurveRunnableCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeCurveRunnableCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickShapeCurveRunnable : public QQuickShapeCurveRunnable {
public:
  using QQuickShapeCurveRunnable::QQuickShapeCurveRunnable;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QRunnable3runEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuickShapeCurveRunnable::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall0 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickShapeCurveRunnable::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall1 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall2 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall3 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall4 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall5 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall6 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickShapeCurveRunnableCall7 call = reinterpret_cast<CuteQQuickShapeCurveRunnableCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QQuickShapeCurveRunnable::metaObject();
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
    return QQuickShapeCurveRunnable::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickShapeCurveRunnable::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuickShapeCurveRunnable10metaObjectEv(
    const QQuickShapeCurveRunnable *self) {
  return self->metaObject();
}

//  void *QQuickShapeCurveRunnable::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuickShapeCurveRunnable11qt_metacastEPKc(
    QQuickShapeCurveRunnable *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickShapeCurveRunnable::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuickShapeCurveRunnable11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickShapeCurveRunnable *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QQuickShapeCurveRunnable::~QQuickShapeCurveRunnable()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickShapeCurveRunnableD1Ev(
    QQuickShapeCurveRunnable *self) {
  delete self;
}

//  void QQuickShapeCurveRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickShapeCurveRunnable3runEv(
    QQuickShapeCurveRunnable *self) {
  self->run();
}

//  void QQuickShapeCurveRunnable::done(QQuickShapeCurveRunnable *self_)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickShapeCurveRunnable4doneEPS_(
    QQuickShapeCurveRunnable *self,
    QQuickShapeCurveRunnable *self_) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickShapeCurveRunnable")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "done(QQuickShapeCurveRunnable *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "done(QQuickShapeCurveRunnable *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&self_)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QQuickShapeCurveRunnable as the QRunnable it is built on
extern "C" Q_DECL_EXPORT
QRunnable *ritual_cast_QQuickShapeCurveRunnable_QRunnable(
    QQuickShapeCurveRunnable *self) {
  return static_cast<QRunnable *>(self);
}

//  a Python function taken by a CuteQQuickShapeCurveRunnable, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickShapeCurveRunnable(
    QQuickShapeCurveRunnable *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickShapeCurveRunnable *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickShapeCurveRunnable, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickShapeCurveRunnable() {
  return &QQuickShapeCurveRunnable::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQuickShapeCurveRunnable::isInitialized
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickShapeCurveRunnable13isInitialized(
    QQuickShapeCurveRunnable *self) {
  return self->isInitialized;
}

//  writes the data member bool QQuickShapeCurveRunnable::isInitialized
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRunnable13isInitialized(
    QQuickShapeCurveRunnable *self,
    bool value) {
  self->isInitialized = value;
}

//  reads the data member bool QQuickShapeCurveRunnable::isAsync
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickShapeCurveRunnable7isAsync(
    QQuickShapeCurveRunnable *self) {
  return self->isAsync;
}

//  writes the data member bool QQuickShapeCurveRunnable::isAsync
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRunnable7isAsync(
    QQuickShapeCurveRunnable *self,
    bool value) {
  self->isAsync = value;
}

//  reads the data member bool QQuickShapeCurveRunnable::isDone
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickShapeCurveRunnable6isDone(
    QQuickShapeCurveRunnable *self) {
  return self->isDone;
}

//  writes the data member bool QQuickShapeCurveRunnable::isDone
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRunnable6isDone(
    QQuickShapeCurveRunnable *self,
    bool value) {
  self->isDone = value;
}

//  reads the data member bool QQuickShapeCurveRunnable::orphaned
extern "C" Q_DECL_EXPORT
bool ritual_get_24QQuickShapeCurveRunnable8orphaned(
    QQuickShapeCurveRunnable *self) {
  return self->orphaned;
}

//  writes the data member bool QQuickShapeCurveRunnable::orphaned
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRunnable8orphaned(
    QQuickShapeCurveRunnable *self,
    bool value) {
  self->orphaned = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QQuickShapeCurveRenderer::PathData
//      QQuickShapeCurveRunnable::pathData
extern "C" Q_DECL_EXPORT
QQuickShapeCurveRenderer::PathData *ritual_get_24QQuickShapeCurveRunnable8pathData(
    QQuickShapeCurveRunnable *self) {
  return &self->pathData;
}

//  writes the data member QQuickShapeCurveRenderer::PathData
//      QQuickShapeCurveRunnable::pathData
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickShapeCurveRunnable8pathData(
    QQuickShapeCurveRunnable *self,
    const QQuickShapeCurveRenderer::PathData *value) {
  self->pathData = *value;
}
