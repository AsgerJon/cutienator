//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapes/
//  6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/private/qquickshapegenericrenderer_p.h>
#include <QtGui/private/qtriangulator_p.h>
#include <QtGui/private/qtriangulatingstroker_p.h>
#include <rhi/qrhi.h>
#include <QSGVertexColorMaterial>
#include <QSGTextureProvider>
#include <private/qsgplaintexture_p.h>
#include <QtQuick/private/qsggradientcache_p.h>
#if QT_CONFIG(thread)
#include <QtCore/QThreadPool>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 307, as _ZN25QQuickShapeStrokeRunnable3runEv
inline void QQuickShapeStrokeRunnable::run()
{
    QQuickShapeGenericRenderer::triangulateStroke(path, pen, strokeColor, &strokeVertices, clipSize, triangulationScale);
    // Emit done signal on main thread, since connected to lambda there
    QMetaObject::invokeMethod(qApp, [this]() { emit done(this); }, Qt::QueuedConnection);
}
//  -----------------------------------------------------------------------

//  A QQuickShapeStrokeRunnable that Python can take functions over in. Every QQuickShapeStrokeRunnable
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickShapeStrokeRunnableCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickShapeStrokeRunnableCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickShapeStrokeRunnableCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeStrokeRunnableCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeStrokeRunnableCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeStrokeRunnableCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeStrokeRunnableCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeStrokeRunnableCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickShapeStrokeRunnable : public QQuickShapeStrokeRunnable {
public:
  using QQuickShapeStrokeRunnable::QQuickShapeStrokeRunnable;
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

  //  void QQuickShapeStrokeRunnable::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickShapeStrokeRunnableCall0 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickShapeStrokeRunnable::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickShapeStrokeRunnableCall1 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall1>(taken[1]);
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
      CuteQQuickShapeStrokeRunnableCall2 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall2>(taken[2]);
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
      CuteQQuickShapeStrokeRunnableCall3 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall3>(taken[3]);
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
      CuteQQuickShapeStrokeRunnableCall4 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall4>(taken[4]);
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
      CuteQQuickShapeStrokeRunnableCall5 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall5>(taken[5]);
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
      CuteQQuickShapeStrokeRunnableCall6 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall6>(taken[6]);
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
      CuteQQuickShapeStrokeRunnableCall7 call = reinterpret_cast<CuteQQuickShapeStrokeRunnableCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickShapeStrokeRunnable::metaObject();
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
    return QQuickShapeStrokeRunnable::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickShapeStrokeRunnable::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQuickShapeStrokeRunnable10metaObjectEv(
    const QQuickShapeStrokeRunnable *self) {
  return self->metaObject();
}

//  void *QQuickShapeStrokeRunnable::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQuickShapeStrokeRunnable11qt_metacastEPKc(
    QQuickShapeStrokeRunnable *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickShapeStrokeRunnable::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQuickShapeStrokeRunnable11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickShapeStrokeRunnable *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQuickShapeStrokeRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeStrokeRunnable3runEv(
    QQuickShapeStrokeRunnable *self) {
  self->run();
}

//  void QQuickShapeStrokeRunnable::done(QQuickShapeStrokeRunnable *self_)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickShapeStrokeRunnable4doneEPS_(
    QQuickShapeStrokeRunnable *self,
    QQuickShapeStrokeRunnable *self_) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickShapeStrokeRunnable")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "done(QQuickShapeStrokeRunnable *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "done(QQuickShapeStrokeRunnable *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&self_)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QQuickShapeStrokeRunnable as the QRunnable it is built on
extern "C" Q_DECL_EXPORT
QRunnable *ritual_cast_QQuickShapeStrokeRunnable_QRunnable(
    QQuickShapeStrokeRunnable *self) {
  return static_cast<QRunnable *>(self);
}

//  a Python function taken by a CuteQQuickShapeStrokeRunnable, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickShapeStrokeRunnable(
    QQuickShapeStrokeRunnable *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickShapeStrokeRunnable *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickShapeStrokeRunnable, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickShapeStrokeRunnable() {
  return &QQuickShapeStrokeRunnable::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpainterpath.h>
#include <QtGui/qpen.h>
#include <QtCore/qsize.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>
#include <QtCore/qlist.h>

//  reads the data member bool QQuickShapeStrokeRunnable::orphaned
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickShapeStrokeRunnable8orphaned(
    QQuickShapeStrokeRunnable *self) {
  return self->orphaned;
}

//  writes the data member bool QQuickShapeStrokeRunnable::orphaned
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeStrokeRunnable8orphaned(
    QQuickShapeStrokeRunnable *self,
    bool value) {
  self->orphaned = value;
}

//  reads the data member QPainterPath QQuickShapeStrokeRunnable::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_25QQuickShapeStrokeRunnable4path(
    QQuickShapeStrokeRunnable *self) {
  return &self->path;
}

//  writes the data member QPainterPath QQuickShapeStrokeRunnable::path
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeStrokeRunnable4path(
    QQuickShapeStrokeRunnable *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member QPen QQuickShapeStrokeRunnable::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_25QQuickShapeStrokeRunnable3pen(
    QQuickShapeStrokeRunnable *self) {
  return &self->pen;
}

//  writes the data member QPen QQuickShapeStrokeRunnable::pen
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeStrokeRunnable3pen(
    QQuickShapeStrokeRunnable *self,
    const QPen *value) {
  self->pen = *value;
}

//  reads the data member QQuickShapeGenericRenderer::Color4ub
//      QQuickShapeStrokeRunnable::strokeColor
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::Color4ub *ritual_get_25QQuickShapeStrokeRunnable11strokeColor(
    QQuickShapeStrokeRunnable *self) {
  return &self->strokeColor;
}

//  writes the data member QQuickShapeGenericRenderer::Color4ub
//      QQuickShapeStrokeRunnable::strokeColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeStrokeRunnable11strokeColor(
    QQuickShapeStrokeRunnable *self,
    const QQuickShapeGenericRenderer::Color4ub *value) {
  self->strokeColor = *value;
}

//  reads the data member QSize QQuickShapeStrokeRunnable::clipSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QQuickShapeStrokeRunnable8clipSize(
    QQuickShapeStrokeRunnable *self) {
  return &self->clipSize;
}

//  writes the data member QSize QQuickShapeStrokeRunnable::clipSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeStrokeRunnable8clipSize(
    QQuickShapeStrokeRunnable *self,
    const QSize *value) {
  self->clipSize = *value;
}

//  reads the data member qreal QQuickShapeStrokeRunnable::triangulationScale
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QQuickShapeStrokeRunnable18triangulationScale(
    QQuickShapeStrokeRunnable *self) {
  return self->triangulationScale;
}

//  writes the data member qreal
//      QQuickShapeStrokeRunnable::triangulationScale
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeStrokeRunnable18triangulationScale(
    QQuickShapeStrokeRunnable *self,
    qreal value) {
  self->triangulationScale = value;
}

//  reads the data member QQuickShapeGenericRenderer::VertexContainerType
//      QQuickShapeStrokeRunnable::strokeVertices
extern "C" Q_DECL_EXPORT
QList<QSGGeometry::ColoredPoint2D> *ritual_get_25QQuickShapeStrokeRunnable14strokeVertices(
    QQuickShapeStrokeRunnable *self) {
  return &self->strokeVertices;
}

//  writes the data member QQuickShapeGenericRenderer::VertexContainerType
//      QQuickShapeStrokeRunnable::strokeVertices
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickShapeStrokeRunnable14strokeVertices(
    QQuickShapeStrokeRunnable *self,
    const QList<QSGGeometry::ColoredPoint2D> *value) {
  self->strokeVertices = *value;
}
