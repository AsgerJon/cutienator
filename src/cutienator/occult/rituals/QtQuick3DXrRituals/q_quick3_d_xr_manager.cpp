//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrmanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3DXr/6.12.0/QtQuick3DXr/private/qtquick3dxrglobal_p.h>
#include <QtQuick3DXr/QtQuick3DXr>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DXr/private/qquick3dxrmanager_p.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QDebug>
#include <QtCore/qjsonobject.h>
#include <QtCore/qjsonarray.h>
#include <QtGui/rhi/qrhi.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <QtQuick/QQuickRenderControl>
#include <QtQuick/QQuickRenderTarget>
#include <QtQuick/QQuickItem>
#include <QtQuick3D/private/qquick3dnode_p.h>
#include <QtQuick3D/private/qquick3dviewport_p.h>
#include <QtQuick3DXr/private/qquick3dxranimationdriver_p.h>
#if defined(Q_OS_VISIONOS)
# include <QtQuick3DXr/private/qquick3dxrmanager_visionos_p.h>
#else
#endif
#include <QtQuick3DXr/private/qquick3dxrorigin_p.h>
#include <QtQuick3DXr/private/qquick3dxrinputmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/xr/quick3dxr/qquick3dxrmanager.cpp, line 121, as _ZNK17QQuick3DXrManager29isMultiViewRenderingSupportedEv
inline bool QQuick3DXrManager::isMultiViewRenderingSupported() const
{
    QRhi *rhi = m_renderControl->rhi();
    return rhi ? rhi->isFeatureSupported(QRhi::MultiView) : false;
}

//  from ../qtquick3d/src/xr/quick3dxr/qquick3dxrmanager.cpp, line 221, as _ZN17QQuick3DXrManager28isMultiviewRenderingDisabledEv
inline bool QQuick3DXrManager::isMultiviewRenderingDisabled()
{
    const bool disabled = qEnvironmentVariableIntValue("QT_QUICK3D_XR_DISABLE_MULTIVIEW") != 0;
    return disabled;
}

//  from ../qtquick3d/src/xr/quick3dxr/qquick3dxrmanager.cpp, line 274, as _ZN17QQuick3DXrManager18preSetupQuickSceneEv
inline void QQuick3DXrManager::preSetupQuickScene()
{
    if (!m_renderControl)
        m_renderControl = new QQuickRenderControl;
    if (!m_quickWindow)
        m_quickWindow = new QQuickWindow(m_renderControl);
}
//  -----------------------------------------------------------------------

//  A QQuick3DXrManager that Python can take functions over in. Every QQuick3DXrManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DXrManagerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DXrManagerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DXrManagerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DXrManagerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DXrManagerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DXrManagerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DXrManagerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DXrManager : public QQuick3DXrManager {
public:
  using QQuick3DXrManager::QQuick3DXrManager;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuick3DXrManager::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DXrManagerCall0 call = reinterpret_cast<CuteQQuick3DXrManagerCall0>(taken[0]);
      bool given = call(this, e, &handled);
      if (handled) return given;
    }
    return QQuick3DXrManager::event(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DXrManagerCall1 call = reinterpret_cast<CuteQQuick3DXrManagerCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DXrManagerCall2 call = reinterpret_cast<CuteQQuick3DXrManagerCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DXrManagerCall3 call = reinterpret_cast<CuteQQuick3DXrManagerCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DXrManagerCall4 call = reinterpret_cast<CuteQQuick3DXrManagerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DXrManagerCall5 call = reinterpret_cast<CuteQQuick3DXrManagerCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DXrManagerCall6 call = reinterpret_cast<CuteQQuick3DXrManagerCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DXrManager::metaObject();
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
    return QQuick3DXrManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DXrManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuick3DXrManager10metaObjectEv(
    const QQuick3DXrManager *self) {
  return self->metaObject();
}

//  void *QQuick3DXrManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuick3DXrManager11qt_metacastEPKc(
    QQuick3DXrManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DXrManager::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuick3DXrManager11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DXrManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QQuick3DXrManagerPrivate *QQuick3DXrManager::d_func()
extern "C" Q_DECL_EXPORT
QQuick3DXrManagerPrivate *ritual_ZN17QQuick3DXrManager6d_funcEv(
    QQuick3DXrManager *self) {
  return self->d_func();
}

//  const QQuick3DXrManagerPrivate *QQuick3DXrManager::d_func() const
extern "C" Q_DECL_EXPORT
const QQuick3DXrManagerPrivate *ritual_ZNK17QQuick3DXrManager6d_funcEv(
    const QQuick3DXrManager *self) {
  return self->d_func();
}

//  bool QQuick3DXrManager::isMultiViewRenderingSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuick3DXrManager29isMultiViewRenderingSupportedEv(
    const QQuick3DXrManager *self) {
  return self->isMultiViewRenderingSupported();
}

//  bool QQuick3DXrManager::isMultiviewRenderingDisabled()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuick3DXrManager28isMultiviewRenderingDisabledEv() {
  return QQuick3DXrManager::isMultiviewRenderingDisabled();
}

//  void QQuick3DXrManager::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager6updateEv(QQuick3DXrManager *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuick3DXrManager")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "update()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "update()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuick3DXrManager::initialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager11initializedEv(QQuick3DXrManager *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuick3DXrManager")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "initialized()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "initialized()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuick3DXrManager::sessionEnded()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager12sessionEndedEv(QQuick3DXrManager *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuick3DXrManager")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "sessionEnded()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "sessionEnded()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuick3DXrManager::xrOriginChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager15xrOriginChangedEv(
    QQuick3DXrManager *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuick3DXrManager")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "xrOriginChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "xrOriginChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuick3DXrManager::frameReady()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager10frameReadyEv(QQuick3DXrManager *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuick3DXrManager")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "frameReady()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "frameReady()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuick3DXrManager::referenceSpaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager21referenceSpaceChangedEv(
    QQuick3DXrManager *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuick3DXrManager")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "referenceSpaceChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "referenceSpaceChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuick3DXrManager::multiViewRenderingEnabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager32multiViewRenderingEnabledChangedEv(
    QQuick3DXrManager *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuick3DXrManager")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "multiViewRenderingEnabledChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "multiViewRenderingEnabledChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  bool QQuick3DXrManager::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuick3DXrManager5eventEP6QEvent(
    QQuick3DXrManager *self,
    QEvent *e) {
  return self->event(e);
}

//  void QQuick3DXrManager::preSetupQuickScene()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuick3DXrManager18preSetupQuickSceneEv(
    QQuick3DXrManager *self) {
  self->preSetupQuickScene();
}

//  a Python function taken by a CuteQQuick3DXrManager, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DXrManager(
    QQuick3DXrManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DXrManager *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DXrManager, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DXrManager() {
  return &QQuick3DXrManager::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickWindow * QQuick3DXrManager::m_quickWindow
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_17QQuick3DXrManager13m_quickWindow(
    QQuick3DXrManager *self) {
  return self->m_quickWindow;
}

//  writes the data member QQuickWindow * QQuick3DXrManager::m_quickWindow
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuick3DXrManager13m_quickWindow(
    QQuick3DXrManager *self,
    QQuickWindow *value) {
  self->m_quickWindow = value;
}

//  reads the data member QQuickRenderControl *
//      QQuick3DXrManager::m_renderControl
extern "C" Q_DECL_EXPORT
QQuickRenderControl *ritual_get_17QQuick3DXrManager15m_renderControl(
    QQuick3DXrManager *self) {
  return self->m_renderControl;
}

//  writes the data member QQuickRenderControl *
//      QQuick3DXrManager::m_renderControl
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuick3DXrManager15m_renderControl(
    QQuick3DXrManager *self,
    QQuickRenderControl *value) {
  self->m_renderControl = value;
}

//  reads the data member QQuick3DViewport * QQuick3DXrManager::m_vrViewport
extern "C" Q_DECL_EXPORT
QQuick3DViewport *ritual_get_17QQuick3DXrManager12m_vrViewport(
    QQuick3DXrManager *self) {
  return self->m_vrViewport;
}

//  writes the data member QQuick3DViewport * QQuick3DXrManager::m_vrViewport
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuick3DXrManager12m_vrViewport(
    QQuick3DXrManager *self,
    QQuick3DViewport *value) {
  self->m_vrViewport = value;
}

//  reads the data member QQuick3DXrOrigin * QQuick3DXrManager::m_xrOrigin
extern "C" Q_DECL_EXPORT
QQuick3DXrOrigin *ritual_get_17QQuick3DXrManager10m_xrOrigin(
    QQuick3DXrManager *self) {
  return self->m_xrOrigin;
}

//  writes the data member QQuick3DXrOrigin * QQuick3DXrManager::m_xrOrigin
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuick3DXrManager10m_xrOrigin(
    QQuick3DXrManager *self,
    QQuick3DXrOrigin *value) {
  self->m_xrOrigin = value;
}

//  reads the data member QQuick3DXrAnimationDriver *
//      QQuick3DXrManager::m_animationDriver
extern "C" Q_DECL_EXPORT
QQuick3DXrAnimationDriver *ritual_get_17QQuick3DXrManager17m_animationDriver(
    QQuick3DXrManager *self) {
  return self->m_animationDriver;
}

//  writes the data member QQuick3DXrAnimationDriver *
//      QQuick3DXrManager::m_animationDriver
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuick3DXrManager17m_animationDriver(
    QQuick3DXrManager *self,
    QQuick3DXrAnimationDriver *value) {
  self->m_animationDriver = value;
}

//  reads the data member bool QQuick3DXrManager::m_xrOriginWarningShown
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuick3DXrManager22m_xrOriginWarningShown(
    QQuick3DXrManager *self) {
  return self->m_xrOriginWarningShown;
}

//  writes the data member bool QQuick3DXrManager::m_xrOriginWarningShown
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuick3DXrManager22m_xrOriginWarningShown(
    QQuick3DXrManager *self,
    bool value) {
  self->m_xrOriginWarningShown = value;
}
