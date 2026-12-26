//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandtextinputv3.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: the line pulling in Qt's 'qxkbcommon_p.h', copied from Qt's
//  source and used by no code here, stands also under
//  '__has_include(<xkbcommon/xkbcommon.h>)', as that header includes
//  xkbcommon's, which a machine with Qt's kit but without the development
//  headers of xkbcommon lacks. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-06: moc's output for 'QWaylandTextInputV3' is
//  pasted in, as the moc of Qt 6.12.0 writes it for Qt's header, with Qt's
//  own code of the functions of the class, which Qt's library keeps to
//  itself, and 10 rituals over them: ritual_cute_text_input_v3_new,
//  ritual_cute_text_input_v3_add, ritual_cute_text_input_v3_focus,
//  ritual_cute_text_input_v3_input_method_query,
//  ritual_cute_text_input_v3_interface,
//  ritual_cute_text_input_v3_interface_name,
//  ritual_cute_text_input_v3_is_surface_enabled,
//  ritual_cute_text_input_v3_send_input_method_event,
//  ritual_cute_text_input_v3_send_key_event and
//  ritual_cute_text_input_v3_set_focus. All of it stands under
//  '__has_include(<wayland-server-core.h>)', as Qt's private header it needs
//  includes the header of the Wayland server library, which a machine with
//  Qt's kit but without the development headers of that library lacks. A
//  copy of a meta-object is a second one: 'qobject_cast' between it and Qt's
//  own does not match. Kept as it is when the generator runs again. Edited
//  by hand on 2026-12-07: 4 rituals more over the code pasted in,
//  ritual_cute_text_input_v3_surface_disabled,
//  ritual_cute_text_input_v3_surface_enabled,
//  ritual_cute_text_input_v3_update_input_method, emitting the signals, and
//  ritual_cute_text_input_v3_tr, under the same '__has_include'. Kept as it
//  is when the generator runs again. Taken out by hand on 2026-12-08 (his
//  decision of the day, Qt's public API alone):
//  ritual_cute_text_input_v3_focus_surface_destroyed, for functions Qt
//  declares private; Qt's code of them stays, as the code copied here
//  connects to them.
//  Put back by hand on 2026-12-08 late evening, on his word ('please
//  implement those four mentioned wayland things'), after a few hours on
//  Qt's public API alone, which left the class without its own functions:
//  Qt's library exports nothing of it, so the copied code stands on Qt's
//  private headers, by his allowance of Qt's private parts where something
//  important needs them. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-26 (the ledger's P347): the method list.
#include <QtCore/qmetaobject.h>
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandtextinputv3.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/qwaylandtextinputv3.h>
#include <QtWaylandCompositor/QWaylandCompositor>
#include <QtWaylandCompositor/qwaylandsurface.h>
#include <QtWaylandCompositor/qwaylandview.h>
#include <QtGui/QGuiApplication>
#include <QtGui/QInputMethodEvent>
#include <QtGui/qpa/qwindowsysteminterface.h>
#if QT_CONFIG(xkbcommon) && __has_include(<xkbcommon/xkbcommon.h>)
#include <QtGui/private/qxkbcommon_p.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if __has_include(<wayland-server-core.h>)
#include <QtWaylandCompositor/private/qwaylandtextinputv3_p.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <QtCore/qxptype_traits.h>
#include <cstring>
#include <memory>
#endif  // __has_include(<wayland-server-core.h>)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 433, as _ZN19QWaylandTextInputV3D1Ev
inline QWaylandTextInputV3::~QWaylandTextInputV3()
{
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QWaylandTextInputV3::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QWaylandTextInputV310metaObjectEv(
    const QWaylandTextInputV3 *self) {
  return self->metaObject();
}

//  QWaylandTextInputV3::~QWaylandTextInputV3()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandTextInputV3D1Ev(QWaylandTextInputV3 *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void *QWaylandTextInputV3::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QWaylandTextInputV311qt_metacastEPKc(
    QWaylandTextInputV3 *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandTextInputV3::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QWaylandTextInputV311qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandTextInputV3 *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}



#if __has_include(<wayland-server-core.h>)
//  Added by hand on 2026-12-06. Qt's library keeps all of
//  QWaylandTextInputV3 to itself: its meta-object, its constructor and
//  every function of it, so a C++ QWaylandTextInputV3 cannot be made, and
//  none of its functions called, by their names. What the moc of Qt 6.12.0
//  writes for Qt's header is pasted in below, cut from its output, and Qt's
//  own code of the functions after it, now that Qt's private header gives
//  what that code reads of QWaylandTextInputV3Private, whose functions Qt's
//  library offers.
//  Qt's log category of text input, which the code writes to and Qt's
//  library offers under no name, is made again, with Qt's name, so the same
//  QT_LOGGING_RULES switch it on.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from moc_qwaylandtextinputv3.cpp, as moc:QWaylandTextInputV3
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN19QWaylandTextInputV3E_t {};
} // unnamed namespace

template <> constexpr inline auto QWaylandTextInputV3::qt_create_metaobjectdata<qt_meta_tag_ZN19QWaylandTextInputV3E_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QWaylandTextInputV3",
        "updateInputMethod",
        "",
        "Qt::InputMethodQueries",
        "queries",
        "surfaceEnabled",
        "QWaylandSurface*",
        "surface",
        "surfaceDisabled"
    };

    QtMocHelpers::UintData qt_methods {
        // Signal 'updateInputMethod'
        QtMocHelpers::SignalData<void(Qt::InputMethodQueries)>(1, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 3, 4 },
        }}),
        // Signal 'surfaceEnabled'
        QtMocHelpers::SignalData<void(QWaylandSurface *)>(5, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 6, 7 },
        }}),
        // Signal 'surfaceDisabled'
        QtMocHelpers::SignalData<void(QWaylandSurface *)>(8, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 6, 7 },
        }}),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QWaylandTextInputV3, qt_meta_tag_ZN19QWaylandTextInputV3E_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QWaylandTextInputV3::staticMetaObject = { {
    QMetaObject::SuperData::link<QWaylandCompositorExtensionTemplate<QWaylandTextInputV3>::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN19QWaylandTextInputV3E_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN19QWaylandTextInputV3E_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN19QWaylandTextInputV3E_t>.metaTypes,
    nullptr
} };

void QWaylandTextInputV3::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QWaylandTextInputV3 *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->updateInputMethod((*reinterpret_cast<std::add_pointer_t<Qt::InputMethodQueries>>(_a[1]))); break;
        case 1: _t->surfaceEnabled((*reinterpret_cast<std::add_pointer_t<QWaylandSurface*>>(_a[1]))); break;
        case 2: _t->surfaceDisabled((*reinterpret_cast<std::add_pointer_t<QWaylandSurface*>>(_a[1]))); break;
        default: ;
        }
    }
    if (_c == QMetaObject::IndexOfMethod) {
        if (QtMocHelpers::indexOfMethod<void (QWaylandTextInputV3::*)(Qt::InputMethodQueries )>(_a, &QWaylandTextInputV3::updateInputMethod, 0))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWaylandTextInputV3::*)(QWaylandSurface * )>(_a, &QWaylandTextInputV3::surfaceEnabled, 1))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWaylandTextInputV3::*)(QWaylandSurface * )>(_a, &QWaylandTextInputV3::surfaceDisabled, 2))
            return;
    }
}

const QMetaObject *QWaylandTextInputV3::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QWaylandTextInputV3::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN19QWaylandTextInputV3E_t>.strings))
        return static_cast<void*>(this);
    return QWaylandCompositorExtensionTemplate<QWaylandTextInputV3>::qt_metacast(_clname);
}

int QWaylandTextInputV3::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QWaylandCompositorExtensionTemplate<QWaylandTextInputV3>::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 3)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 3;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 3)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 3;
    }
    return _id;
}

// SIGNAL 0
void QWaylandTextInputV3::updateInputMethod(Qt::InputMethodQueries _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 0, nullptr, _t1);
}

// SIGNAL 1
void QWaylandTextInputV3::surfaceEnabled(QWaylandSurface * _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 1, nullptr, _t1);
}

// SIGNAL 2
void QWaylandTextInputV3::surfaceDisabled(QWaylandSurface * _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 2, nullptr, _t1);
}
QT_WARNING_POP

//  from ../qtwayland/src/compositor/compositor_api/qwaylandcompositor.cpp, line 76, as _Z29qLcWaylandCompositorTextInputv
inline const QLoggingCategory &qLcWaylandCompositorTextInput()
{
    static const QLoggingCategory category("qt.waylandcompositor.textinput");
    return category;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 502, as _ZN19QWaylandTextInputV39interfaceEv
inline const wl_interface *QWaylandTextInputV3::interface()
{
    return QWaylandTextInputV3Private::interface();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 507, as _ZN19QWaylandTextInputV313interfaceNameEv
inline QByteArray QWaylandTextInputV3::interfaceName()
{
    return QWaylandTextInputV3Private::interfaceName();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 472, as _ZN19QWaylandTextInputV321focusSurfaceDestroyedEPv
inline void QWaylandTextInputV3::focusSurfaceDestroyed(void *)
{
    qCDebug(qLcWaylandCompositorTextInput) << Q_FUNC_INFO;

    Q_D(QWaylandTextInputV3);

    d->focusDestroyListener.reset();

    d->focus = nullptr;
    d->focusResource = nullptr;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 426, as _ZN19QWaylandTextInputV3C1EP14QWaylandObjectP18QWaylandCompositor
inline QWaylandTextInputV3::QWaylandTextInputV3(QWaylandObject *container, QWaylandCompositor *compositor)
    : QWaylandCompositorExtensionTemplate(container, *new QWaylandTextInputV3Private(compositor))
{
    connect(&d_func()->focusDestroyListener, &QWaylandDestroyListener::fired,
            this, &QWaylandTextInputV3::focusSurfaceDestroyed);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 437, as _ZN19QWaylandTextInputV320sendInputMethodEventEP17QInputMethodEvent
inline void QWaylandTextInputV3::sendInputMethodEvent(QInputMethodEvent *event)
{
    Q_D(QWaylandTextInputV3);

    d->sendInputMethodEvent(event);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 444, as _ZN19QWaylandTextInputV312sendKeyEventEP9QKeyEvent
inline void QWaylandTextInputV3::sendKeyEvent(QKeyEvent *event)
{
    Q_D(QWaylandTextInputV3);

    d->sendKeyEvent(event);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 451, as _ZNK19QWaylandTextInputV316inputMethodQueryEN2Qt16InputMethodQueryE8QVariant
inline QVariant QWaylandTextInputV3::inputMethodQuery(Qt::InputMethodQuery property, QVariant argument) const
{
    const Q_D(QWaylandTextInputV3);

    return d->inputMethodQuery(property, argument);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 458, as _ZNK19QWaylandTextInputV35focusEv
inline QWaylandSurface *QWaylandTextInputV3::focus() const
{
    const Q_D(QWaylandTextInputV3);

    return d->focus;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 465, as _ZN19QWaylandTextInputV38setFocusEP15QWaylandSurface
inline void QWaylandTextInputV3::setFocus(QWaylandSurface *surface)
{
    Q_D(QWaylandTextInputV3);

    d->setFocus(surface);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 484, as _ZNK19QWaylandTextInputV316isSurfaceEnabledEP15QWaylandSurface
inline bool QWaylandTextInputV3::isSurfaceEnabled(QWaylandSurface *surface) const
{
    qCDebug(qLcWaylandCompositorTextInput) << Q_FUNC_INFO;

    const Q_D(QWaylandTextInputV3);

    return d->enabledSurfaces.values().contains(surface);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinputv3.cpp, line 493, as _ZN19QWaylandTextInputV33addEP9wl_clientji
inline void QWaylandTextInputV3::add(::wl_client *client, uint32_t id, int version)
{
    qCDebug(qLcWaylandCompositorTextInput) << Q_FUNC_INFO << client << id << version;

    Q_D(QWaylandTextInputV3);

    d->add(client, id, version);
}
//  -----------------------------------------------------------------------

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3(container,
//  compositor)': Qt's constructor, on the code above. The object is of
//  the meta-object pasted in above, not of the one Qt's library keeps.
extern "C" Q_DECL_EXPORT
QWaylandTextInputV3 *ritual_cute_text_input_v3_new(
    QWaylandObject *container,
    QWaylandCompositor *compositor) {
  return new QWaylandTextInputV3(container, compositor);
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.add': Qt's
//  function, on the code above, which binds the Wayland client 'client'
//  to the text input under the number 'id'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_input_v3_add(
    QWaylandTextInputV3 *self,
    ::wl_client *client,
    unsigned int id,
    int version) {
  //  By hand, 2026-12-23 (the ledger's P247), as the 'add' of
  //  QWaylandTextInput in q_wayland_text_input.cpp: false where the client
  //  names an object by 'id' already, or cannot ask for that number.
  using Server = QtWaylandServer::zwp_text_input_v3;
  if (id != 0 && wl_client_get_object(client, id)) return false;
  ::wl_resource *handle = wl_resource_create(
      client, Server::interface(), version, id);
  if (!handle) return false;
  auto *d = self->d_func();
  Server::Resource *resource = d->Server::bind(handle);
  d->Server::m_resource_map.insert(client, resource);
  return true;
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.focus': Qt's
//  function, on the code above.
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_cute_text_input_v3_focus(
    const QWaylandTextInputV3 *self) {
  return self->focus();
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.inputMethodQuery':
//  Qt's function, on the code above; the QVariant Qt gives back is copied
//  for Python, which removes it.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_text_input_v3_input_method_query(
    const QWaylandTextInputV3 *self,
    int property,
    const QVariant *argument) {
  return new QVariant(self->inputMethodQuery(
      static_cast<Qt::InputMethodQuery>(property), *argument));
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.interface': Qt's
//  function, on the code above: the address of the description of the
//  Wayland interface 'zwp_text_input_v3'.
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_cute_text_input_v3_interface() {
  return QWaylandTextInputV3::interface();
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.interfaceName':
//  Qt's function, on the code above; the QByteArray is copied for Python,
//  which removes it.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_text_input_v3_interface_name() {
  return new QByteArray(QWaylandTextInputV3::interfaceName());
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.isSurfaceEnabled':
//  Qt's function, on the code above.
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_input_v3_is_surface_enabled(
    const QWaylandTextInputV3 *self,
    QWaylandSurface *surface) {
  return self->isSurfaceEnabled(surface);
}

//  Added by hand on 2026-12-06, for
//  'QWaylandTextInputV3.sendInputMethodEvent': Qt's function, on the code
//  above. Qt reads the event and keeps nothing of it.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_v3_send_input_method_event(
    QWaylandTextInputV3 *self,
    QInputMethodEvent *event) {
  self->sendInputMethodEvent(event);
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.sendKeyEvent':
//  Qt's function, on the code above. Qt reads the event and keeps nothing
//  of it.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_v3_send_key_event(
    QWaylandTextInputV3 *self,
    QKeyEvent *event) {
  self->sendKeyEvent(event);
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInputV3.setFocus': Qt's
//  function, on the code above.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_v3_set_focus(
    QWaylandTextInputV3 *self,
    QWaylandSurface *surface) {
  self->setFocus(surface);
}

//  Added by hand on 2026-12-07, for 'QWaylandTextInputV3.surfaceDisabled',
//  'surfaceEnabled' and 'updateInputMethod': each emits its signal by the
//  function moc writes for it, pasted in above, as Qt's own code emits it
//  ('emit q->surfaceEnabled(focus)'). That function names the meta-object
//  pasted in above, and a text input Qt made has the one in Qt's library;
//  both are built on the same QWaylandCompositorExtension of Qt's library,
//  so the signal has the same number in both, and the one emitted is the
//  object's own whichever it has. The join of the members of
//  Qt::InputMethodQuery comes as its number, an unsigned one, since Qt's
//  'ImQueryAll' is 0xffffffff, and is made the QFlags again as it is.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_v3_surface_disabled(
    QWaylandTextInputV3 *self,
    QWaylandSurface *surface) {
  self->surfaceDisabled(surface);
}

extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_v3_surface_enabled(
    QWaylandTextInputV3 *self,
    QWaylandSurface *surface) {
  self->surfaceEnabled(surface);
}

extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_v3_update_input_method(
    QWaylandTextInputV3 *self,
    unsigned int queries) {
  self->updateInputMethod(Qt::InputMethodQueries::fromInt(
      static_cast<Qt::InputMethodQueries::Int>(queries)));
}

//  Added by hand on 2026-12-07, for 'QWaylandTextInputV3.tr': the 'tr' the
//  macro Q_OBJECT writes into the class, which asks the meta-object pasted
//  in above to translate; Qt's 'QMetaObject::tr', which Qt's library
//  offers, translates in the context of the name of the class,
//  'QWaylandTextInputV3', the same in that meta-object as in Qt's own. The
//  text Qt gives back is copied for Python, which removes it.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_text_input_v3_tr(const char *s, const char *c, int n) {
  return new QString(QWaylandTextInputV3::tr(s, c, n));
}

//  the method list moc wrote for QWaylandTextInputV3, for
//      'QMetaMethod.fromSignal' and 'QMetaObject.staticMetaObject'. By hand on
//      2026-12-26 (the ledger's P347): RitualGenerator writes it only where
//      Python can make an object of the class.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandTextInputV3() {
  return &QWaylandTextInputV3::staticMetaObject;
}

#endif  // __has_include(<wayland-server-core.h>)
