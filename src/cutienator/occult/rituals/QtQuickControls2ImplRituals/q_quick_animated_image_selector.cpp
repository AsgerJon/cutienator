//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Impl/6.12.0/QtQuickControls2Impl/private/qquickimageselector_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qtquickcontrols2implglobal_p.h>
#include <QtQuickControls2Impl/QtQuickControls2Impl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qquickimageselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlproperty.h>
#include <QtCore/qproperty.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Impl/private/qquickimageselector_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtCore/qcache.h>
#include <QtCore/qdir.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qfileselector.h>
#include <QtCore/qloggingcategory.h>
#include <QtQml/qqmlcontext.h>
#include <QtQml/qqmlfile.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 22, as local:qquickimageselector.cpp:DEFAULT_CACHE
Q_STATIC_LOGGING_CATEGORY(lcQtQuickControlsImageSelector, "qt.quick.controls.imageselector")

static const int DEFAULT_CACHE = 500;

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 26, as local:qquickimageselector.cpp:cacheSize
static inline int cacheSize()
{
    static bool ok = false;
    static const int size = qEnvironmentVariableIntValue("QT_QUICK_CONTROLS_IMAGESELECTOR_CACHE", &ok);
    return ok ? size : DEFAULT_CACHE;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 181, as _ZN19QQuickImageSelector10classBeginEv
inline void QQuickImageSelector::classBegin()
{
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 185, as _ZN19QQuickImageSelector17componentCompleteEv
inline void QQuickImageSelector::componentComplete()
{
    setUrl(m_property.read().toUrl());
    m_complete = true;
    updateSource();
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 171, as _ZN19QQuickImageSelector5writeERK8QVariant
inline void QQuickImageSelector::write(const QVariant &value)
{
    setUrl(value.toUrl());
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 176, as _ZN19QQuickImageSelector9setTargetERK12QQmlProperty
inline void QQuickImageSelector::setTarget(const QQmlProperty &property)
{
    m_property = property;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 79, as _ZN19QQuickImageSelectorC2EP7QObject
inline QQuickImageSelector::QQuickImageSelector(QObject *parent)
    : QObject(parent),
      m_cache(cacheSize() > 0)
{
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickimageselector.cpp, line 312, as _ZNK27QQuickAnimatedImageSelector14fileExtensionsEv
inline QStringList QQuickAnimatedImageSelector::fileExtensions() const
{
    static const QStringList extensions = QStringList() << QStringLiteral("webp") << QStringLiteral("gif");
    return extensions;
}
//  -----------------------------------------------------------------------

//  Only a class built on QQuickAnimatedImageSelector may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickAnimatedImageSelector : QQuickAnimatedImageSelector {
  using QQuickAnimatedImageSelector::fileExtensions;
};

//  A QQuickAnimatedImageSelector that Python can take functions over in. Every QQuickAnimatedImageSelector
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QString> * (*CuteQQuickAnimatedImageSelectorCall0)(const void *, int *);
typedef void (*CuteQQuickAnimatedImageSelectorCall1)(const void *, const QVariant *, int *);
typedef void (*CuteQQuickAnimatedImageSelectorCall2)(const void *, const QQmlProperty *, int *);
typedef void (*CuteQQuickAnimatedImageSelectorCall3)(const void *, int *);
typedef void (*CuteQQuickAnimatedImageSelectorCall4)(const void *, int *);
typedef bool (*CuteQQuickAnimatedImageSelectorCall5)(const void *, QUntypedBindable *, const QUntypedBindable *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickAnimatedImageSelectorCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickAnimatedImageSelectorCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnimatedImageSelectorCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnimatedImageSelectorCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnimatedImageSelectorCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnimatedImageSelectorCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickAnimatedImageSelectorCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickAnimatedImageSelector : public QQuickAnimatedImageSelector {
public:
  using QQuickAnimatedImageSelector::QQuickAnimatedImageSelector;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QQuickImageSelector14fileExtensionsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QQmlPropertyValueInterceptor5writeERK8QVariant")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QQmlPropertyValueInterceptor9setTargetERK12QQmlProperty")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QQmlPropertyValueInterceptor8bindableEP16QUntypedBindableS0_")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QStringList QQuickAnimatedImageSelector::fileExtensions() const
  QStringList fileExtensions() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall0 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall0>(taken[0]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickAnimatedImageSelector::fileExtensions();
  }

  //  void QQuickImageSelector::write(const QVariant &value)
  void write(const QVariant &value) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall1 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall1>(taken[1]);
      cuteCall(this, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickImageSelector::write(value);
  }

  //  void QQuickImageSelector::setTarget(const QQmlProperty &property)
  void setTarget(const QQmlProperty &property) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall2 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall2>(taken[2]);
      cuteCall(this, &property, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickImageSelector::setTarget(property);
  }

  //  void QQuickImageSelector::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall3 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickImageSelector::classBegin();
  }

  //  void QQuickImageSelector::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall4 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickImageSelector::componentComplete();
  }

  //  bool QQmlPropertyValueInterceptor::bindable(QUntypedBindable
  //      *bindable, QUntypedBindable target)
  bool bindable(
      QUntypedBindable *bindable,
      QUntypedBindable target) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall5 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, bindable, &target, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlPropertyValueInterceptor::bindable(bindable, target);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall6 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall7 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall8 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall9 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall10 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall11 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickAnimatedImageSelectorCall12 cuteCall = reinterpret_cast<CuteQQuickAnimatedImageSelectorCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickAnimatedImageSelector::metaObject();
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
    return QQuickAnimatedImageSelector::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickAnimatedImageSelector::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QQuickAnimatedImageSelector10metaObjectEv(
    const QQuickAnimatedImageSelector *self) {
  return self->metaObject();
}

//  void *QQuickAnimatedImageSelector::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QQuickAnimatedImageSelector11qt_metacastEPKc(
    QQuickAnimatedImageSelector *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickAnimatedImageSelector::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QQuickAnimatedImageSelector11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickAnimatedImageSelector *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QStringList QQuickAnimatedImageSelector::fileExtensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK27QQuickAnimatedImageSelector14fileExtensionsEv(
    const QQuickAnimatedImageSelector *self) {
  return new QList<QString>(self->fileExtensions());
}

//  a Python function taken by a CuteQQuickAnimatedImageSelector, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickAnimatedImageSelector(
    QQuickAnimatedImageSelector *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickAnimatedImageSelector *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickAnimatedImageSelector, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickAnimatedImageSelector() {
  return &QQuickAnimatedImageSelector::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QStringList QQuickAnimatedImageSelector::fileExtensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK27QQuickAnimatedImageSelector14fileExtensionsEv(
    const QQuickAnimatedImageSelector *self) {
  return new QList<QString>(
      static_cast<const OwnQQuickAnimatedImageSelector *>(self)->OwnQQuickAnimatedImageSelector::fileExtensions());
}
