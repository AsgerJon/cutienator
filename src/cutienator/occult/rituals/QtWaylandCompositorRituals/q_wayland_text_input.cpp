//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandtextinput.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the line pulling in Qt's 'qxkbcommon_p.h',
//  copied from Qt's source and used by no code here, stands also under
//  '__has_include(<xkbcommon/xkbcommon.h>)', as that header includes
//  xkbcommon's, which a machine with Qt's kit but without the development
//  headers of xkbcommon lacks. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-06: moc's output for 'QWaylandTextInput' is
//  pasted in, as the moc of Qt 6.12.0 writes it for Qt's header, with Qt's
//  own code of the functions of the class, which Qt's library keeps to
//  itself, and 15 rituals over them: ritual_cute_text_input_new,
//  ritual_cute_text_input_add, ritual_cute_text_input_focus,
//  ritual_cute_text_input_focus_surface_destroyed,
//  ritual_cute_text_input_input_method_query,
//  ritual_cute_text_input_interface,
//  ritual_cute_text_input_interface_name,
//  ritual_cute_text_input_is_surface_enabled,
//  ritual_cute_text_input_send_input_method_event,
//  ritual_cute_text_input_send_input_panel_state,
//  ritual_cute_text_input_send_key_event,
//  ritual_cute_text_input_send_locale,
//  ritual_cute_text_input_send_modifiers_map,
//  ritual_cute_text_input_send_text_direction and
//  ritual_cute_text_input_set_focus. All of it stands under
//  '__has_include(<wayland-server-core.h>)', as Qt's private header it needs
//  includes the header of the Wayland server library, which a machine with
//  Qt's kit but without the development headers of that library lacks. A
//  copy of a meta-object is a second one: 'qobject_cast' between it and
//  Qt's own does not match. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-07: 4 rituals more over the code pasted in,
//  ritual_cute_text_input_surface_disabled,
//  ritual_cute_text_input_surface_enabled,
//  ritual_cute_text_input_update_input_method, emitting the signals, and
//  ritual_cute_text_input_tr, under the same '__has_include'. Kept as it
//  is when the generator runs again.
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandtextinput.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/qwaylandtextinput.h>
#include <QtWaylandCompositor/QWaylandCompositor>
#include <QtWaylandCompositor/qwaylandsurface.h>
#include <QtWaylandCompositor/qwaylandview.h>
#include <QtWaylandCompositor/qwaylandinputmethodcontrol.h>
#include <QtGui/QGuiApplication>
#include <QtGui/QInputMethodEvent>
#if QT_CONFIG(xkbcommon) && __has_include(<xkbcommon/xkbcommon.h>)
#include <QtGui/private/qxkbcommon_p.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if __has_include(<wayland-server-core.h>)
#include <QtWaylandCompositor/private/qwaylandtextinput_p.h>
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

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 518, as _ZN17QWaylandTextInputD1Ev
inline QWaylandTextInput::~QWaylandTextInput()
{
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QWaylandTextInput::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QWaylandTextInput10metaObjectEv(
    const QWaylandTextInput *self) {
  return self->metaObject();
}

//  QWaylandTextInput::~QWaylandTextInput()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QWaylandTextInputD1Ev(QWaylandTextInput *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void *QWaylandTextInput::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QWaylandTextInput11qt_metacastEPKc(
    QWaylandTextInput *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandTextInput::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QWaylandTextInput11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandTextInput *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QWaylandTextInputPrivate *QWaylandTextInput::d_func()
extern "C" Q_DECL_EXPORT
QWaylandTextInputPrivate *ritual_ZN17QWaylandTextInput6d_funcEv(
    QWaylandTextInput *self) {
  return self->d_func();
}

//  const QWaylandTextInputPrivate *QWaylandTextInput::d_func() const
extern "C" Q_DECL_EXPORT
const QWaylandTextInputPrivate *ritual_ZNK17QWaylandTextInput6d_funcEv(
    const QWaylandTextInput *self) {
  return self->d_func();
}

#if __has_include(<wayland-server-core.h>)
//  Added by hand on 2026-12-06. Qt's library keeps all of QWaylandTextInput
//  to itself: its meta-object, its constructor and every function of it,
//  so a C++ QWaylandTextInput cannot be made, and none of its functions
//  called, by their names. What the moc of Qt 6.12.0 writes for Qt's header
//  is pasted in below, cut from its output, and Qt's own code of the
//  functions after it, now that Qt's private header gives what that code
//  reads of QWaylandTextInputPrivate, whose functions Qt's library offers.
//  Qt's log category of input methods, which 'sendModifiersMap' writes to
//  and Qt's library offers under no name, is made again, with Qt's name, so
//  the same QT_LOGGING_RULES switch it on. The names of the modifiers Qt's
//  'sendModifiersMap' compares with are xkbcommon's; where its header is
//  not read here they are written as Qt writes them for a Qt without
//  xkbcommon, the same four words.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from moc_qwaylandtextinput.cpp, as moc:QWaylandTextInput
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN17QWaylandTextInputE_t {};
} // unnamed namespace

template <> constexpr inline auto QWaylandTextInput::qt_create_metaobjectdata<qt_meta_tag_ZN17QWaylandTextInputE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QWaylandTextInput",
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
    return QtMocHelpers::metaObjectData<QWaylandTextInput, qt_meta_tag_ZN17QWaylandTextInputE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QWaylandTextInput::staticMetaObject = { {
    QMetaObject::SuperData::link<QWaylandCompositorExtensionTemplate<QWaylandTextInput>::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QWaylandTextInputE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QWaylandTextInputE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN17QWaylandTextInputE_t>.metaTypes,
    nullptr
} };

void QWaylandTextInput::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QWaylandTextInput *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->updateInputMethod((*reinterpret_cast<std::add_pointer_t<Qt::InputMethodQueries>>(_a[1]))); break;
        case 1: _t->surfaceEnabled((*reinterpret_cast<std::add_pointer_t<QWaylandSurface*>>(_a[1]))); break;
        case 2: _t->surfaceDisabled((*reinterpret_cast<std::add_pointer_t<QWaylandSurface*>>(_a[1]))); break;
        default: ;
        }
    }
    if (_c == QMetaObject::IndexOfMethod) {
        if (QtMocHelpers::indexOfMethod<void (QWaylandTextInput::*)(Qt::InputMethodQueries )>(_a, &QWaylandTextInput::updateInputMethod, 0))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWaylandTextInput::*)(QWaylandSurface * )>(_a, &QWaylandTextInput::surfaceEnabled, 1))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWaylandTextInput::*)(QWaylandSurface * )>(_a, &QWaylandTextInput::surfaceDisabled, 2))
            return;
    }
}

const QMetaObject *QWaylandTextInput::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QWaylandTextInput::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN17QWaylandTextInputE_t>.strings))
        return static_cast<void*>(this);
    return QWaylandCompositorExtensionTemplate<QWaylandTextInput>::qt_metacast(_clname);
}

int QWaylandTextInput::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QWaylandCompositorExtensionTemplate<QWaylandTextInput>::qt_metacall(_c, _id, _a);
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
void QWaylandTextInput::updateInputMethod(Qt::InputMethodQueries _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 0, nullptr, _t1);
}

// SIGNAL 1
void QWaylandTextInput::surfaceEnabled(QWaylandSurface * _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 1, nullptr, _t1);
}

// SIGNAL 2
void QWaylandTextInput::surfaceDisabled(QWaylandSurface * _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 2, nullptr, _t1);
}
QT_WARNING_POP

//  from ../qtwayland/src/compositor/compositor_api/qwaylandcompositor.cpp, line 75, as _Z32qLcWaylandCompositorInputMethodsv
inline const QLoggingCategory &qLcWaylandCompositorInputMethods()
{
    static const QLoggingCategory category("qt.waylandcompositor.inputmethods");
    return category;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 307
#ifndef XKB_MOD_NAME_SHIFT
#define XKB_MOD_NAME_SHIFT   "Shift"
#endif
#ifndef XKB_MOD_NAME_CTRL
#define XKB_MOD_NAME_CTRL    "Control"
#endif
#ifndef XKB_MOD_NAME_ALT
#define XKB_MOD_NAME_ALT     "Mod1"
#endif
#ifndef XKB_MOD_NAME_LOGO
#define XKB_MOD_NAME_LOGO    "Mod4"
#endif

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 536, as _ZN17QWaylandTextInput19sendInputPanelStateEv
inline void QWaylandTextInput::sendInputPanelState()
{
    Q_D(QWaylandTextInput);

    d->sendInputPanelState();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 543, as _ZN17QWaylandTextInput17sendTextDirectionEv
inline void QWaylandTextInput::sendTextDirection()
{
    Q_D(QWaylandTextInput);

    d->sendTextDirection();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 550, as _ZN17QWaylandTextInput10sendLocaleEv
inline void QWaylandTextInput::sendLocale()
{
    Q_D(QWaylandTextInput);

    d->sendLocale();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 578, as _ZN17QWaylandTextInput21focusSurfaceDestroyedEPv
inline void QWaylandTextInput::focusSurfaceDestroyed(void *)
{
    Q_D(QWaylandTextInput);

    d->focusDestroyListener.reset();

    d->focus = nullptr;
    d->focusResource = nullptr;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 502, as _ZN17QWaylandTextInputC1EP14QWaylandObjectP18QWaylandCompositor
inline QWaylandTextInput::QWaylandTextInput(QWaylandObject *container, QWaylandCompositor *compositor)
    : QWaylandCompositorExtensionTemplate(container, *new QWaylandTextInputPrivate(compositor))
{
    connect(&d_func()->focusDestroyListener, &QWaylandDestroyListener::fired,
            this, &QWaylandTextInput::focusSurfaceDestroyed);

    connect(qApp->inputMethod(), &QInputMethod::visibleChanged,
            this, &QWaylandTextInput::sendInputPanelState);
    connect(qApp->inputMethod(), &QInputMethod::keyboardRectangleChanged,
            this, &QWaylandTextInput::sendInputPanelState);
    connect(qApp->inputMethod(), &QInputMethod::inputDirectionChanged,
            this, &QWaylandTextInput::sendTextDirection);
    connect(qApp->inputMethod(), &QInputMethod::localeChanged,
            this, &QWaylandTextInput::sendLocale);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 522, as _ZN17QWaylandTextInput20sendInputMethodEventEP17QInputMethodEvent
inline void QWaylandTextInput::sendInputMethodEvent(QInputMethodEvent *event)
{
    Q_D(QWaylandTextInput);

    d->sendInputMethodEvent(event);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 529, as _ZN17QWaylandTextInput12sendKeyEventEP9QKeyEvent
inline void QWaylandTextInput::sendKeyEvent(QKeyEvent *event)
{
    Q_D(QWaylandTextInput);

    d->sendKeyEvent(event);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 557, as _ZNK17QWaylandTextInput16inputMethodQueryEN2Qt16InputMethodQueryE8QVariant
inline QVariant QWaylandTextInput::inputMethodQuery(Qt::InputMethodQuery property, QVariant argument) const
{
    const Q_D(QWaylandTextInput);

    return d->inputMethodQuery(property, argument);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 564, as _ZNK17QWaylandTextInput5focusEv
inline QWaylandSurface *QWaylandTextInput::focus() const
{
    const Q_D(QWaylandTextInput);

    return d->focus;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 571, as _ZN17QWaylandTextInput8setFocusEP15QWaylandSurface
inline void QWaylandTextInput::setFocus(QWaylandSurface *surface)
{
    Q_D(QWaylandTextInput);

    d->setFocus(surface);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 588, as _ZNK17QWaylandTextInput16isSurfaceEnabledEP15QWaylandSurface
inline bool QWaylandTextInput::isSurfaceEnabled(QWaylandSurface *surface) const
{
    const Q_D(QWaylandTextInput);

    return d->enabledSurfaces.values().contains(surface);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 595, as _ZN17QWaylandTextInput3addEP9wl_clientji
inline void QWaylandTextInput::add(::wl_client *client, uint32_t id, int version)
{
    Q_D(QWaylandTextInput);

    d->add(client, id, version);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 602, as _ZN17QWaylandTextInput9interfaceEv
inline const wl_interface *QWaylandTextInput::interface()
{
    return QWaylandTextInputPrivate::interface();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 607, as _ZN17QWaylandTextInput13interfaceNameEv
inline QByteArray QWaylandTextInput::interfaceName()
{
    return QWaylandTextInputPrivate::interfaceName();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 613, as _ZN17QWaylandTextInput16sendModifiersMapERK10QByteArray
inline void QWaylandTextInput::sendModifiersMap(const QByteArray &modifiersMap)
{
    Q_D(QWaylandTextInput);

    const QList<QByteArray> modifiers = modifiersMap.split('\0');

    int numModifiers = modifiers.size();
    if (modifiers.last().isEmpty())
        numModifiers--;

    for (int i = 0; i < numModifiers; ++i) {
        const auto modString = modifiers.at(i);
        if (modString == XKB_MOD_NAME_SHIFT)
            d->shiftModifierMask = 1 << i;
        else if (modString == XKB_MOD_NAME_CTRL)
            d->controlModifierMask = 1 << i;
        else if (modString == XKB_MOD_NAME_ALT)
            d->altModifierMask = 1 << i;
        else if (modString == XKB_MOD_NAME_LOGO)
            d->metaModifierMask = 1 << i;
        else
            qCDebug(qLcWaylandCompositorInputMethods) << "unsupported modifier name " << modString;
    }
    d->sendModifiersMap(modifiersMap);
}
//  -----------------------------------------------------------------------

//  Added by hand on 2026-12-06, for 'QWaylandTextInput(container,
//  compositor)': Qt's constructor, on the code above. The object is of
//  the meta-object pasted in above, not of the one Qt's library keeps.
//  Qt's constructor connects the input method of the application, which
//  it reaches as 'qApp', a QGuiApplication: with no QGuiApplication, where
//  Qt's code would read an object that is not there, nothing is made and
//  the ritual gives no address, which Python raises for.
extern "C" Q_DECL_EXPORT
QWaylandTextInput *ritual_cute_text_input_new(
    QWaylandObject *container,
    QWaylandCompositor *compositor) {
  if (!qobject_cast<QGuiApplication *>(QCoreApplication::instance()))
    return nullptr;
  return new QWaylandTextInput(container, compositor);
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.add': what Qt's
//  function does, which binds the Wayland client 'client' to the text
//  input under the number 'id': the steps of the 'add' qtwaylandscanner
//  writes for 'zwp_text_input_v2', which C++ marks 'private' and Summon
//  lets through. Qt's 'bind' hands what 'wl_resource_create' gave to
//  'wl_resource_set_implementation' without asking whether it gave
//  anything, and the program crashes where libwayland made nothing: for
//  a number the client has not asked for as its next one, which
//  libwayland refuses and tells the client of ('invalid new id'). Qt's
//  code asserts, in a debug build only, that the client names no object
//  by 'id' yet; libwayland would put the new object in the place of the
//  one there. Both give false here, with nothing bound, which Python
//  raises for; else true. 0 has libwayland choose the number, as Qt's
//  'add' without one does.
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_input_add(
    QWaylandTextInput *self,
    ::wl_client *client,
    unsigned int id,
    int version) {
  using Server = QtWaylandServer::zwp_text_input_v2;
  if (id != 0 && wl_client_get_object(client, id))
    return false;
  ::wl_resource *handle = wl_resource_create(
      client, Server::interface(), version, id);
  if (!handle)
    return false;
  QWaylandTextInputPrivate *d = self->d_func();
  Server::Resource *resource = d->Server::bind(handle);
  d->Server::m_resource_map.insert(client, resource);
  return true;
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.focus': Qt's
//  function, on the code above.
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_cute_text_input_focus(
    const QWaylandTextInput *self) {
  return self->focus();
}

//  Added by hand on 2026-12-06, for
//  'QWaylandTextInput.focusSurfaceDestroyed': Qt's function, on the code
//  above. Qt reads nothing of 'a0', the Wayland resource that went.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_focus_surface_destroyed(
    QWaylandTextInput *self,
    void *a0) {
  self->focusSurfaceDestroyed(a0);
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.inputMethodQuery':
//  Qt's function, on the code above. The member of the enum comes as its
//  number, an unsigned one, since Qt's 'ImQueryAll' is 0xffffffff; the
//  QVariant Qt gives back is copied for Python, which removes it.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_text_input_input_method_query(
    const QWaylandTextInput *self,
    unsigned int property,
    const QVariant *argument) {
  return new QVariant(self->inputMethodQuery(
      static_cast<Qt::InputMethodQuery>(property), *argument));
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.interface': Qt's
//  function, on the code above: the address of the description of the
//  Wayland interface 'zwp_text_input_v2'.
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_cute_text_input_interface() {
  return QWaylandTextInput::interface();
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.interfaceName':
//  Qt's function, on the code above; the QByteArray is copied for Python,
//  which removes it.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_text_input_interface_name() {
  return new QByteArray(QWaylandTextInput::interfaceName());
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.isSurfaceEnabled':
//  Qt's function, on the code above.
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_input_is_surface_enabled(
    const QWaylandTextInput *self,
    QWaylandSurface *surface) {
  return self->isSurfaceEnabled(surface);
}

//  Added by hand on 2026-12-06, for
//  'QWaylandTextInput.sendInputMethodEvent': Qt's function, on the code
//  above. Qt reads the event and keeps nothing of it.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_send_input_method_event(
    QWaylandTextInput *self,
    QInputMethodEvent *event) {
  self->sendInputMethodEvent(event);
}

//  Added by hand on 2026-12-06, for
//  'QWaylandTextInput.sendInputPanelState': Qt's private function, on the
//  code above, which Qt runs when the input method of the application
//  shows, hides or moves its keyboard.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_send_input_panel_state(
    QWaylandTextInput *self) {
  self->sendInputPanelState();
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.sendKeyEvent':
//  Qt's function, on the code above. Qt reads the event and keeps nothing
//  of it.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_send_key_event(
    QWaylandTextInput *self,
    QKeyEvent *event) {
  self->sendKeyEvent(event);
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.sendLocale': Qt's
//  private function, on the code above, which Qt runs when the input
//  method of the application changes its locale.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_send_locale(QWaylandTextInput *self) {
  self->sendLocale();
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.sendModifiersMap':
//  Qt's function, on the code above. Qt's code sends the map to the client
//  that has the focus without asking whether one has it, and reads an
//  object that is not there when none has: so with no client in focus
//  nothing is done and the ritual gives false, which Python raises for;
//  else it gives true.
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_input_send_modifiers_map(
    QWaylandTextInput *self,
    const QByteArray *modifiersMap) {
  if (!self->d_func()->focusResource)
    return false;
  self->sendModifiersMap(*modifiersMap);
  return true;
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.sendTextDirection':
//  Qt's private function, on the code above, which Qt runs when the input
//  method of the application changes its direction of text.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_send_text_direction(QWaylandTextInput *self) {
  self->sendTextDirection();
}

//  Added by hand on 2026-12-06, for 'QWaylandTextInput.setFocus': Qt's
//  function, on the code above. Qt's code asks the compositor of the
//  text input for a serial number when it tells a client it loses the
//  focus or gets it, without asking whether there is a compositor: a
//  text input made with none would crash there. So, with no compositor,
//  where Qt's code would tell a client, nothing is done and the ritual
//  gives false, which Python raises for; else it gives true. The two
//  conditions are those of Qt's 'QWaylandTextInputPrivate::setFocus'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_input_set_focus(
    QWaylandTextInput *self,
    QWaylandSurface *surface) {
  const QWaylandTextInputPrivate *d = self->d_func();
  if (!d->compositor) {
    const bool leaves = d->focusResource && d->focus != surface;
    QtWaylandServer::zwp_text_input_v2::Resource *resource = surface
        ? d->resourceMap().value(surface->waylandClient()) : nullptr;
    const bool enters = resource
        && (d->focus != surface || d->focusResource != resource);
    if (leaves || enters)
      return false;
  }
  self->setFocus(surface);
  return true;
}

//  Added by hand on 2026-12-07, for 'QWaylandTextInput.surfaceDisabled',
//  'surfaceEnabled' and 'updateInputMethod': each emits its signal by the
//  function moc writes for it, pasted in above, as Qt's own code emits it
//  ('emit q->surfaceEnabled(s)'). That function names the meta-object
//  pasted in above, and a text input Qt made has the one in Qt's library;
//  both are built on the same QWaylandCompositorExtension of Qt's library,
//  so the signal has the same number in both, and the one emitted is the
//  object's own whichever it has. The join of the members of
//  Qt::InputMethodQuery comes as its number, an unsigned one, since Qt's
//  'ImQueryAll' is 0xffffffff, and is made the QFlags again as it is.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_surface_disabled(
    QWaylandTextInput *self,
    QWaylandSurface *surface) {
  self->surfaceDisabled(surface);
}

extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_surface_enabled(
    QWaylandTextInput *self,
    QWaylandSurface *surface) {
  self->surfaceEnabled(surface);
}

extern "C" Q_DECL_EXPORT
void ritual_cute_text_input_update_input_method(
    QWaylandTextInput *self,
    unsigned int queries) {
  self->updateInputMethod(Qt::InputMethodQueries::fromInt(
      static_cast<Qt::InputMethodQueries::Int>(queries)));
}

//  Added by hand on 2026-12-07, for 'QWaylandTextInput.tr': the 'tr' the
//  macro Q_OBJECT writes into the class, which asks the meta-object pasted
//  in above to translate; Qt's 'QMetaObject::tr', which Qt's library
//  offers, translates in the context of the name of the class,
//  'QWaylandTextInput', the same in that meta-object as in Qt's own. The
//  text Qt gives back is copied for Python, which removes it.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_text_input_tr(const char *s, const char *c, int n) {
  return new QString(QWaylandTextInput::tr(s, c, n));
}
#endif  // __has_include(<wayland-server-core.h>)
