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

//  from ../qtdeclarative/src/quickshapes/qquickshapegenericrenderer.cpp, line 299, as _ZN23QQuickShapeFillRunnable3runEv
inline void QQuickShapeFillRunnable::run()
{
    QQuickShapeGenericRenderer::triangulateFill(path, fillColor, &fillVertices, &fillIndices, &indexType,
                                                supportsElementIndexUint, triangulationScale);
    // Emit done signal on main thread, since connected to lambda there
    QMetaObject::invokeMethod(qApp, [this]() { emit done(this); }, Qt::QueuedConnection);
}
//  -----------------------------------------------------------------------

//  A QQuickShapeFillRunnable that Python can take functions over in. Every QQuickShapeFillRunnable
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickShapeFillRunnableCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickShapeFillRunnableCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickShapeFillRunnableCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeFillRunnableCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeFillRunnableCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeFillRunnableCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeFillRunnableCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickShapeFillRunnableCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickShapeFillRunnable : public QQuickShapeFillRunnable {
public:
  using QQuickShapeFillRunnable::QQuickShapeFillRunnable;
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

  //  void QQuickShapeFillRunnable::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickShapeFillRunnableCall0 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickShapeFillRunnable::run();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickShapeFillRunnableCall1 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall1>(taken[1]);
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
      CuteQQuickShapeFillRunnableCall2 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall2>(taken[2]);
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
      CuteQQuickShapeFillRunnableCall3 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall3>(taken[3]);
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
      CuteQQuickShapeFillRunnableCall4 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall4>(taken[4]);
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
      CuteQQuickShapeFillRunnableCall5 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall5>(taken[5]);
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
      CuteQQuickShapeFillRunnableCall6 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall6>(taken[6]);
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
      CuteQQuickShapeFillRunnableCall7 call = reinterpret_cast<CuteQQuickShapeFillRunnableCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickShapeFillRunnable::metaObject();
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
    return QQuickShapeFillRunnable::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickShapeFillRunnable::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQuickShapeFillRunnable10metaObjectEv(
    const QQuickShapeFillRunnable *self) {
  return self->metaObject();
}

//  void *QQuickShapeFillRunnable::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQuickShapeFillRunnable11qt_metacastEPKc(
    QQuickShapeFillRunnable *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickShapeFillRunnable::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQuickShapeFillRunnable11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickShapeFillRunnable *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQuickShapeFillRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickShapeFillRunnable3runEv(
    QQuickShapeFillRunnable *self) {
  self->run();
}

//  void QQuickShapeFillRunnable::done(QQuickShapeFillRunnable *self_)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQuickShapeFillRunnable4doneEPS_(
    QQuickShapeFillRunnable *self,
    QQuickShapeFillRunnable *self_) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickShapeFillRunnable")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "done(QQuickShapeFillRunnable *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "done(QQuickShapeFillRunnable *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&self_)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QQuickShapeFillRunnable as the QRunnable it is built on
extern "C" Q_DECL_EXPORT
QRunnable *ritual_cast_QQuickShapeFillRunnable_QRunnable(
    QQuickShapeFillRunnable *self) {
  return static_cast<QRunnable *>(self);
}

//  a Python function taken by a CuteQQuickShapeFillRunnable, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickShapeFillRunnable(
    QQuickShapeFillRunnable *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickShapeFillRunnable *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickShapeFillRunnable, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickShapeFillRunnable() {
  return &QQuickShapeFillRunnable::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qpainterpath.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qsggeometry.h>
#include <QtCore/qlist.h>

//  reads the data member bool QQuickShapeFillRunnable::orphaned
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuickShapeFillRunnable8orphaned(
    QQuickShapeFillRunnable *self) {
  return self->orphaned;
}

//  writes the data member bool QQuickShapeFillRunnable::orphaned
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable8orphaned(
    QQuickShapeFillRunnable *self,
    bool value) {
  self->orphaned = value;
}

//  reads the data member QPainterPath QQuickShapeFillRunnable::path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_23QQuickShapeFillRunnable4path(
    QQuickShapeFillRunnable *self) {
  return &self->path;
}

//  writes the data member QPainterPath QQuickShapeFillRunnable::path
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable4path(
    QQuickShapeFillRunnable *self,
    const QPainterPath *value) {
  self->path = *value;
}

//  reads the data member QQuickShapeGenericRenderer::Color4ub
//      QQuickShapeFillRunnable::fillColor
extern "C" Q_DECL_EXPORT
QQuickShapeGenericRenderer::Color4ub *ritual_get_23QQuickShapeFillRunnable9fillColor(
    QQuickShapeFillRunnable *self) {
  return &self->fillColor;
}

//  writes the data member QQuickShapeGenericRenderer::Color4ub
//      QQuickShapeFillRunnable::fillColor
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable9fillColor(
    QQuickShapeFillRunnable *self,
    const QQuickShapeGenericRenderer::Color4ub *value) {
  self->fillColor = *value;
}

//  reads the data member bool
//      QQuickShapeFillRunnable::supportsElementIndexUint
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQuickShapeFillRunnable24supportsElementIndexUint(
    QQuickShapeFillRunnable *self) {
  return self->supportsElementIndexUint;
}

//  writes the data member bool
//      QQuickShapeFillRunnable::supportsElementIndexUint
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable24supportsElementIndexUint(
    QQuickShapeFillRunnable *self,
    bool value) {
  self->supportsElementIndexUint = value;
}

//  reads the data member qreal QQuickShapeFillRunnable::triangulationScale
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QQuickShapeFillRunnable18triangulationScale(
    QQuickShapeFillRunnable *self) {
  return self->triangulationScale;
}

//  writes the data member qreal QQuickShapeFillRunnable::triangulationScale
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable18triangulationScale(
    QQuickShapeFillRunnable *self,
    qreal value) {
  self->triangulationScale = value;
}

//  reads the data member QQuickShapeGenericRenderer::VertexContainerType
//      QQuickShapeFillRunnable::fillVertices
extern "C" Q_DECL_EXPORT
QList<QSGGeometry::ColoredPoint2D> *ritual_get_23QQuickShapeFillRunnable12fillVertices(
    QQuickShapeFillRunnable *self) {
  return &self->fillVertices;
}

//  writes the data member QQuickShapeGenericRenderer::VertexContainerType
//      QQuickShapeFillRunnable::fillVertices
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable12fillVertices(
    QQuickShapeFillRunnable *self,
    const QList<QSGGeometry::ColoredPoint2D> *value) {
  self->fillVertices = *value;
}

//  reads the data member QQuickShapeGenericRenderer::IndexContainerType
//      QQuickShapeFillRunnable::fillIndices
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_23QQuickShapeFillRunnable11fillIndices(
    QQuickShapeFillRunnable *self) {
  return &self->fillIndices;
}

//  writes the data member QQuickShapeGenericRenderer::IndexContainerType
//      QQuickShapeFillRunnable::fillIndices
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable11fillIndices(
    QQuickShapeFillRunnable *self,
    const QList<unsigned int> *value) {
  self->fillIndices = *value;
}

//  reads the data member QSGGeometry::Type
//      QQuickShapeFillRunnable::indexType
extern "C" Q_DECL_EXPORT
QSGGeometry::Type ritual_get_23QQuickShapeFillRunnable9indexType(
    QQuickShapeFillRunnable *self) {
  return self->indexType;
}

//  writes the data member QSGGeometry::Type
//      QQuickShapeFillRunnable::indexType
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickShapeFillRunnable9indexType(
    QQuickShapeFillRunnable *self,
    QSGGeometry::Type value) {
  self->indexType = value;
}
