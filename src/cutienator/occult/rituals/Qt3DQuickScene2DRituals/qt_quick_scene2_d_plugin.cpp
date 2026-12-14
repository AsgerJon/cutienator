//  Written by hand on 2026-12-12 from
//  Qt3DQuickScene2D/qtquickscene2dplugin.h and
//  qtquickscene2dplugin.cpp, Qt 6.12.0, from Qt's source, in the
//  place of the stand-in ClassGenerator wrote (gap list of 2026-12-12,
//  group standins), and kept by hand; see bin/dev_tooling/by_hand.txt.
//  Kept as it is when RitualGenerator runs again.
//  No Qt installs 'qtquickscene2dplugin.h': Qt builds the class into the
//  QML plugin of 'QtQuick.Scene2D' alone (CMakeLists.txt of
//  qt3d/src/quick3d/quick3dscene2d, the target 'qtquickscene2dplugin'),
//  'qml/QtQuick/Scene2D/libqtquickscene2dplugin.so' on Linux, which offers
//  no name of the class, only the plugin's own 'qt_plugin_instance' and
//  'qt_plugin_query_metadata_v2'. So this file carries the class as Qt
//  declares it, what moc writes for it, and its one function, all from
//  Qt's source; the target file is the one place they are compiled. A
//  copy of a meta-object is a second one: 'qobject_cast' between an
//  object made here and the one the QML engine makes from Qt's plugin
//  does not match.
#include <QtQml/qqmlextensionplugin.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because no Qt installs the header of the class and
//  Qt's plugin carries its code under no name.
//  Copyright (C) 2017 The Qt Company Ltd.
//  It stays under the license of each file it comes from, as its own
//  SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only

//  from qt3d/src/quick3d/quick3dscene2d/qtquickscene2dplugin.h, line 11,
//  the class as Qt declares it
QT_BEGIN_NAMESPACE

class QtQuickScene2DPlugin : public QQmlExtensionPlugin
{
    Q_OBJECT
    Q_PLUGIN_METADATA(IID QQmlExtensionInterface_iid)
public:
    QtQuickScene2DPlugin(QObject *parent = 0) : QQmlExtensionPlugin(parent) { }
    void registerTypes(const char *uri) override;
};

QT_END_NAMESPACE

//  from moc_qtquickscene2dplugin.cpp, as the moc of Qt 6.12.0 writes it
//  for that header, without the plugin's own 'qt_plugin_instance' and
//  'qt_plugin_query_metadata_v2' (QT_MOC_EXPORT_PLUGIN_V2), which would
//  make the target file a Qt plugin
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN20QtQuickScene2DPluginE_t {};
} // unnamed namespace

template <> constexpr inline auto QtQuickScene2DPlugin::qt_create_metaobjectdata<qt_meta_tag_ZN20QtQuickScene2DPluginE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QtQuickScene2DPlugin"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QtQuickScene2DPlugin, qt_meta_tag_ZN20QtQuickScene2DPluginE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QtQuickScene2DPlugin::staticMetaObject = { {
    QMetaObject::SuperData::link<QQmlExtensionPlugin::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN20QtQuickScene2DPluginE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN20QtQuickScene2DPluginE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN20QtQuickScene2DPluginE_t>.metaTypes,
    nullptr
} };

void QtQuickScene2DPlugin::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QtQuickScene2DPlugin *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QtQuickScene2DPlugin::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QtQuickScene2DPlugin::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN20QtQuickScene2DPluginE_t>.strings))
        return static_cast<void*>(this);
    return QQmlExtensionPlugin::qt_metacast(_clname);
}

int QtQuickScene2DPlugin::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QQmlExtensionPlugin::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from qt3d/src/quick3d/quick3dscene2d/qtquickscene2dplugin.cpp, line
//  14, as _ZN20QtQuickScene2DPlugin13registerTypesEPKc. Qt's body only
//  stores the addresses of 'qml_register_types_QtQuick_Scene2D' and
//  'Qt3DRender::initScene2dPlugin' in two volatile locals and drops them,
//  so that the linker keeps Qt's plugin joined to libQt63DQuickScene2D,
//  which does the work itself: the QQmlModuleRegistration qmltyperegistrar
//  writes registers the module 'QtQuick.Scene2D' as the library is loaded,
//  and Q_COREAPP_STARTUP_FUNCTION(initScene2dPlugin) tells the render
//  aspect of Qt3DRender of its plugin 'scene2d' as the application is
//  made, or then, where one runs already. Both names are those of
//  Qt3DQuickScene2D's private header 'qt3dquickscene2d_global_p.h', which
//  cutienator does not use (Qt's public API alone, his decision of
//  2026-12-08), and the target file is joined to libQt63DQuickScene2D
//  anyway. Run, Qt's body does nothing, and so does this one.
QT_BEGIN_NAMESPACE

void QtQuickScene2DPlugin::registerTypes(const char *)
{
}

QT_END_NAMESPACE
//  -----------------------------------------------------------------------

//  A QtQuickScene2DPlugin that Python can take functions over in. Every QtQuickScene2DPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQtQuickScene2DPluginCall0)(const void *, const char *, int *);
typedef void (*CuteQtQuickScene2DPluginCall1)(const void *, int *);
typedef void (*CuteQtQuickScene2DPluginCall2)(const void *, QQmlEngine *, const char *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtQuickScene2DPluginCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQtQuickScene2DPluginCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtQuickScene2DPluginCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtQuickScene2DPluginCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtQuickScene2DPluginCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtQuickScene2DPluginCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQtQuickScene2DPluginCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQtQuickScene2DPlugin : public QtQuickScene2DPlugin {
public:
  using QtQuickScene2DPlugin::QtQuickScene2DPlugin;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QQmlTypesExtensionInterface13registerTypesEPKc")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQmlExtensionPlugin15unregisterTypesEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQmlExtensionInterface16initializeEngineEP10QQmlEnginePKc")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QtQuickScene2DPlugin::registerTypes(const char *uri)
  void registerTypes(const char *uri) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall0 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall0>(taken[0]);
      cuteCall(this, uri, &cuteHandled);
      if (cuteHandled) return;
    }
    QtQuickScene2DPlugin::registerTypes(uri);
  }

  //  void QQmlExtensionPlugin::unregisterTypes()
  void unregisterTypes() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall1 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlExtensionPlugin::unregisterTypes();
  }

  //  void QQmlExtensionPlugin::initializeEngine(QQmlEngine *engine, const
  //      char *uri)
  void initializeEngine(QQmlEngine *engine, const char *uri) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall2 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall2>(taken[2]);
      cuteCall(this, engine, uri, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlExtensionPlugin::initializeEngine(engine, uri);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall3 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall4 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall5 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall6 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall7 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall8 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQtQuickScene2DPluginCall9 cuteCall = reinterpret_cast<CuteQtQuickScene2DPluginCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QtQuickScene2DPlugin::metaObject();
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
    return QtQuickScene2DPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QtQuickScene2DPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QtQuickScene2DPlugin10metaObjectEv(
    const QtQuickScene2DPlugin *self) {
  return self->metaObject();
}

//  void *QtQuickScene2DPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QtQuickScene2DPlugin11qt_metacastEPKc(
    QtQuickScene2DPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QtQuickScene2DPlugin::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QtQuickScene2DPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    QtQuickScene2DPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QtQuickScene2DPlugin::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QtQuickScene2DPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QtQuickScene2DPlugin::tr(s, c, n));
}

//  QtQuickScene2DPlugin::QtQuickScene2DPlugin(QObject *parent)
extern "C" Q_DECL_EXPORT
QtQuickScene2DPlugin *ritual_ZN20QtQuickScene2DPluginC1EP7QObject(
    QObject *parent) {
  return new CuteQtQuickScene2DPlugin(parent);
}

//  void QtQuickScene2DPlugin::registerTypes(const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QtQuickScene2DPlugin13registerTypesEPKc(
    QtQuickScene2DPlugin *self,
    const char *uri) {
  self->registerTypes(uri);
}

//  a Python function taken by a CuteQtQuickScene2DPlugin, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtQuickScene2DPlugin(
    QtQuickScene2DPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtQuickScene2DPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for QtQuickScene2DPlugin, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QtQuickScene2DPlugin() {
  return &QtQuickScene2DPlugin::staticMetaObject;
}

//  The ritual below was 'ritual_own_...registerTypes...' until
//  2026-12-14 (the ledger's P52): RetakeExpert takes a ritual of that
//  name out of a file a hand wrote where RitualGenerator writes none, so
//  it has a hand's name, as every ritual a hand adds.
//  void QtQuickScene2DPlugin::registerTypes(const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_scene2d_plugin_register_types_own(
    QtQuickScene2DPlugin *self,
    const char *uri) {
  self->QtQuickScene2DPlugin::registerTypes(uri);
}
