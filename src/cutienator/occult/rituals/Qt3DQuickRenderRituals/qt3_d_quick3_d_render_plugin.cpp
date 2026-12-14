//  Written by hand on 2026-12-12 from
//  Qt3DQuickRender/qt3dquick3drenderplugin.h and
//  qt3dquick3drenderplugin.cpp, Qt 6.12.0, from Qt's source, in the
//  place of the stand-in ClassGenerator wrote (gap list of 2026-12-12,
//  group standins), and kept by hand; see bin/dev_tooling/by_hand.txt.
//  Kept as it is when RitualGenerator runs again.
//  No Qt installs 'qt3dquick3drenderplugin.h': Qt builds the class into
//  the QML plugin of 'Qt3D.Render' alone (CMakeLists.txt of
//  qt3d/src/quick3d/quick3drender, the target 'quick3drenderplugin'),
//  'qml/Qt3D/Render/libquick3drenderplugin.so' on Linux, which offers no
//  name of the class, only the plugin's own 'qt_plugin_instance' and
//  'qt_plugin_query_metadata_v2'. So this file carries the class as Qt
//  declares it, what moc writes for it, and its one function, all from
//  Qt's source; the target file is the one place they are compiled. A
//  copy of a meta-object is a second one: 'qobject_cast' between an
//  object made here and the one the QML engine makes from Qt's plugin
//  does not match.
#include <QtQml/QQmlExtensionPlugin>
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
//  Copyright (C) 2014 Klaralvdalens Datakonsult AB (KDAB).
//  Copyright (C) 2016 The Qt Company Ltd and/or its subsidiary(-ies).
//  It stays under the license of each file it comes from, as its own
//  SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only

//  from qt3d/src/quick3d/quick3drender/qt3dquick3drenderplugin.h, line 11,
//  the class as Qt declares it
QT_BEGIN_NAMESPACE

class Qt3DQuick3DRenderPlugin : public QQmlExtensionPlugin
{
    Q_OBJECT
    Q_PLUGIN_METADATA(IID QQmlExtensionInterface_iid)
public:
    Qt3DQuick3DRenderPlugin(QObject *parent = 0) : QQmlExtensionPlugin(parent) { }
    void registerTypes(const char *uri) override;
};

QT_END_NAMESPACE

//  from moc_qt3dquick3drenderplugin.cpp, as the moc of Qt 6.12.0 writes it
//  for that header, without the plugin's own 'qt_plugin_instance' and
//  'qt_plugin_query_metadata_v2' (QT_MOC_EXPORT_PLUGIN_V2), which would
//  make the target file a Qt plugin
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN23Qt3DQuick3DRenderPluginE_t {};
} // unnamed namespace

template <> constexpr inline auto Qt3DQuick3DRenderPlugin::qt_create_metaobjectdata<qt_meta_tag_ZN23Qt3DQuick3DRenderPluginE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "Qt3DQuick3DRenderPlugin"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<Qt3DQuick3DRenderPlugin, qt_meta_tag_ZN23Qt3DQuick3DRenderPluginE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject Qt3DQuick3DRenderPlugin::staticMetaObject = { {
    QMetaObject::SuperData::link<QQmlExtensionPlugin::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23Qt3DQuick3DRenderPluginE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23Qt3DQuick3DRenderPluginE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN23Qt3DQuick3DRenderPluginE_t>.metaTypes,
    nullptr
} };

void Qt3DQuick3DRenderPlugin::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<Qt3DQuick3DRenderPlugin *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *Qt3DQuick3DRenderPlugin::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *Qt3DQuick3DRenderPlugin::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN23Qt3DQuick3DRenderPluginE_t>.strings))
        return static_cast<void*>(this);
    return QQmlExtensionPlugin::qt_metacast(_clname);
}

int Qt3DQuick3DRenderPlugin::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QQmlExtensionPlugin::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from qt3d/src/quick3d/quick3drender/qt3dquick3drenderplugin.cpp, line
//  17, as _ZN23Qt3DQuick3DRenderPlugin13registerTypesEPKc. Qt's body only
//  stores the addresses of 'qml_register_types_Qt3D_Render' and
//  'Qt3DRender::Quick::Quick3DRender_initialize' in two volatile locals
//  and drops them, so that the linker keeps Qt's plugin joined to
//  libQt63DQuickRender, which does the work itself as it is loaded: the
//  QQmlModuleRegistration qmltyperegistrar writes registers the module
//  'Qt3D.Render', and Q_CONSTRUCTOR_FUNCTION(Quick3DRender_initialize) its
//  node factory. Both names are those of Qt3DQuickRender's private header
//  'qt3dquickrender_global_p.h', which cutienator does not use (Qt's
//  public API alone, his decision of 2026-12-08). No ritual of
//  Qt3DQuickRender calls into libQt63DQuickRender, so on Linux, where the
//  target file is linked with '-Wl,--as-needed', and on Windows, where an
//  import library joins only what is called, the target file is not
//  joined to libQt63DQuickRender; on macOS it is joined to it all the
//  same. Rituals opens libQt63DQuickRender itself on Linux, before the
//  target file ('Rituals._createOpened', 'Linux.prepareOpening'), so
//  there, as on macOS, the first call of a ritual of this part loads it
//  and its own registrations run, as they do when Qt's plugin loads it;
//  on Windows it stays unloaded. Nothing here needs it: a QML engine
//  that imports 'Qt3D.Render' loads Qt's plugin, and with it that
//  library.
//  Run, Qt's body does nothing, and so does this one.
QT_BEGIN_NAMESPACE

void Qt3DQuick3DRenderPlugin::registerTypes(const char *)
{
}

QT_END_NAMESPACE
//  -----------------------------------------------------------------------

//  A Qt3DQuick3DRenderPlugin that Python can take functions over in. Every Qt3DQuick3DRenderPlugin
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DQuick3DRenderPluginCall0)(const void *, const char *, int *);
typedef void (*CuteQt3DQuick3DRenderPluginCall1)(const void *, int *);
typedef void (*CuteQt3DQuick3DRenderPluginCall2)(const void *, QQmlEngine *, const char *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DQuick3DRenderPluginCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DQuick3DRenderPluginCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DQuick3DRenderPluginCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DQuick3DRenderPluginCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DQuick3DRenderPluginCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DQuick3DRenderPluginCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DQuick3DRenderPluginCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DQuick3DRenderPlugin : public Qt3DQuick3DRenderPlugin {
public:
  using Qt3DQuick3DRenderPlugin::Qt3DQuick3DRenderPlugin;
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

  //  void Qt3DQuick3DRenderPlugin::registerTypes(const char *uri)
  void registerTypes(const char *uri) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DQuick3DRenderPluginCall0 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall0>(taken[0]);
      cuteCall(this, uri, &cuteHandled);
      if (cuteHandled) return;
    }
    Qt3DQuick3DRenderPlugin::registerTypes(uri);
  }

  //  void QQmlExtensionPlugin::unregisterTypes()
  void unregisterTypes() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DQuick3DRenderPluginCall1 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall1>(taken[1]);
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
      CuteQt3DQuick3DRenderPluginCall2 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall2>(taken[2]);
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
      CuteQt3DQuick3DRenderPluginCall3 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall3>(taken[3]);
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
      CuteQt3DQuick3DRenderPluginCall4 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall4>(taken[4]);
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
      CuteQt3DQuick3DRenderPluginCall5 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall5>(taken[5]);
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
      CuteQt3DQuick3DRenderPluginCall6 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall6>(taken[6]);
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
      CuteQt3DQuick3DRenderPluginCall7 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall7>(taken[7]);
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
      CuteQt3DQuick3DRenderPluginCall8 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall8>(taken[8]);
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
      CuteQt3DQuick3DRenderPluginCall9 cuteCall = reinterpret_cast<CuteQt3DQuick3DRenderPluginCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DQuick3DRenderPlugin::metaObject();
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
    return Qt3DQuick3DRenderPlugin::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DQuick3DRenderPlugin::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23Qt3DQuick3DRenderPlugin10metaObjectEv(
    const Qt3DQuick3DRenderPlugin *self) {
  return self->metaObject();
}

//  void *Qt3DQuick3DRenderPlugin::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23Qt3DQuick3DRenderPlugin11qt_metacastEPKc(
    Qt3DQuick3DRenderPlugin *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DQuick3DRenderPlugin::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23Qt3DQuick3DRenderPlugin11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DQuick3DRenderPlugin *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DQuick3DRenderPlugin::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23Qt3DQuick3DRenderPlugin2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DQuick3DRenderPlugin::tr(s, c, n));
}

//  Qt3DQuick3DRenderPlugin::Qt3DQuick3DRenderPlugin(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DQuick3DRenderPlugin *ritual_ZN23Qt3DQuick3DRenderPluginC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DQuick3DRenderPlugin(parent);
}

//  void Qt3DQuick3DRenderPlugin::registerTypes(const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_ZN23Qt3DQuick3DRenderPlugin13registerTypesEPKc(
    Qt3DQuick3DRenderPlugin *self,
    const char *uri) {
  self->registerTypes(uri);
}

//  a Python function taken by a CuteQt3DQuick3DRenderPlugin, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DQuick3DRenderPlugin(
    Qt3DQuick3DRenderPlugin *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DQuick3DRenderPlugin *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DQuick3DRenderPlugin, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DQuick3DRenderPlugin() {
  return &Qt3DQuick3DRenderPlugin::staticMetaObject;
}

//  The ritual below was 'ritual_own_...registerTypes...' until
//  2026-12-14 (the ledger's P52): RetakeExpert takes a ritual of that
//  name out of a file a hand wrote where RitualGenerator writes none, so
//  it has a hand's name, as every ritual a hand adds.
//  void Qt3DQuick3DRenderPlugin::registerTypes(const char *uri)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick3d_render_plugin_register_types_own(
    Qt3DQuick3DRenderPlugin *self,
    const char *uri) {
  self->Qt3DQuick3DRenderPlugin::registerTypes(uri);
}
