//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandqttextinputmethod.h, Qt 6.12.0.
//  Edited by hand on 2026-12-06: Qt's own code of the class, copied from
//  its source so that it compiles here, with moc's output for its header,
//  under '__has_include(<wayland-server-core.h>)', and 15 rituals running
//  it: ritual_cute_qt_text_input_method_new, _add,
//  _focus_surface_destroyed, _focused_surface, _input_method_query,
//  _interface, _interface_name, _is_surface_enabled,
//  _send_input_direction_changed, _send_input_method_event,
//  _send_key_event, _send_keyboard_rectangle_changed, _send_locale_changed,
//  _send_visible_changed and _set_focus, each name after the first with
//  'ritual_cute_qt_text_input_method' before it. A copy of a meta-object is
//  a second one: 'qobject_cast' between it and Qt's own does not match.
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-07: 4 rituals more over the same code,
//  ritual_cute_qt_text_input_method_surface_disabled, _surface_enabled
//  and _update_input_method, emitting the signals, and _tr, each name
//  after the first with 'ritual_cute_qt_text_input_method' before it,
//  under the same '__has_include'. Kept as it is when the generator runs
//  again.
#include <QtWaylandCompositor/qwaylandqttextinputmethod.h>

//  const QMetaObject *QWaylandQtTextInputMethod::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QWaylandQtTextInputMethod10metaObjectEv(
    const QWaylandQtTextInputMethod *self) {
  return self->metaObject();
}

//  void *QWaylandQtTextInputMethod::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QWaylandQtTextInputMethod11qt_metacastEPKc(
    QWaylandQtTextInputMethod *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQtTextInputMethod::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QWaylandQtTextInputMethod11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQtTextInputMethod *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QWaylandQtTextInputMethodPrivate *QWaylandQtTextInputMethod::d_func()
extern "C" Q_DECL_EXPORT
QWaylandQtTextInputMethodPrivate *ritual_ZN25QWaylandQtTextInputMethod6d_funcEv(
    QWaylandQtTextInputMethod *self) {
  return self->d_func();
}

//  const QWaylandQtTextInputMethodPrivate
//      *QWaylandQtTextInputMethod::d_func() const
extern "C" Q_DECL_EXPORT
const QWaylandQtTextInputMethodPrivate *ritual_ZNK25QWaylandQtTextInputMethod6d_funcEv(
    const QWaylandQtTextInputMethod *self) {
  return self->d_func();
}

//  QWaylandQtTextInputMethod::~QWaylandQtTextInputMethod()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QWaylandQtTextInputMethodD1Ev(
    QWaylandQtTextInputMethod *self) {
  delete self;
}

//  Added by hand on 2026-12-06, for the cute QWaylandQtTextInputMethod:
//  Qt's library offers no name for any function of the class, since Qt's
//  header does not mark it for use from outside Qt. So what follows is
//  Qt's own code of the class, copied from its source, with what moc
//  writes for its header: the class then is whole here too, and every
//  ritual below runs Qt's code as Qt wrote it. It stands under
//  '__has_include(<wayland-server-core.h>)', as the neighbours do, because
//  Qt's private header it needs includes the header of the Wayland server
//  library, which a machine with Qt's kit but without the development
//  headers of the Wayland server library lacks.
#if __has_include(<wayland-server-core.h>)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandqttextinputmethod_p.h>
#include <QtWaylandCompositor/qwaylandcompositor.h>
#include <QtWaylandCompositor/qwaylandsurface.h>
#include <QtGui/qevent.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qinputmethod.h>
#include <QtGui/qcolor.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <cstring>
#include <memory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word 'inline' put before
//  it where Qt did not write it, save the destructor, which stays as
//  Qt wrote it so that the compiler writes the class's table of virtual
//  functions here, and moc's output. One more change, by hand: Qt's
//  logging category 'qLcWaylandCompositorInputMethods' is one more name
//  Qt's library does not offer, so the category of that name
//  ("qt.waylandcompositor.inputmethods") is made here once more, as
//  'cuteLcQtTextInputMethod', and the code says that name.

QT_BEGIN_NAMESPACE

Q_STATIC_LOGGING_CATEGORY(cuteLcQtTextInputMethod,
                          "qt.waylandcompositor.inputmethods")

//  from moc of Qt 6.12.0, run on qwaylandqttextinputmethod.h
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN25QWaylandQtTextInputMethodE_t {};
} // unnamed namespace

template <> constexpr inline auto QWaylandQtTextInputMethod::qt_create_metaobjectdata<qt_meta_tag_ZN25QWaylandQtTextInputMethodE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QWaylandQtTextInputMethod",
        "updateInputMethod",
        "",
        "Qt::InputMethodQueries",
        "queries",
        "surfaceEnabled",
        "QWaylandSurface*",
        "surface",
        "surfaceDisabled",
        "sendVisibleChanged",
        "sendKeyboardRectangleChanged",
        "sendInputDirectionChanged",
        "sendLocaleChanged",
        "focusSurfaceDestroyed"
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
        // Slot 'sendVisibleChanged'
        QtMocHelpers::SlotData<void()>(9, 2, QMC::AccessPrivate, QMetaType::Void),
        // Slot 'sendKeyboardRectangleChanged'
        QtMocHelpers::SlotData<void()>(10, 2, QMC::AccessPrivate, QMetaType::Void),
        // Slot 'sendInputDirectionChanged'
        QtMocHelpers::SlotData<void()>(11, 2, QMC::AccessPrivate, QMetaType::Void),
        // Slot 'sendLocaleChanged'
        QtMocHelpers::SlotData<void()>(12, 2, QMC::AccessPrivate, QMetaType::Void),
        // Slot 'focusSurfaceDestroyed'
        QtMocHelpers::SlotData<void()>(13, 2, QMC::AccessPrivate, QMetaType::Void),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QWaylandQtTextInputMethod, qt_meta_tag_ZN25QWaylandQtTextInputMethodE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QWaylandQtTextInputMethod::staticMetaObject = { {
    QMetaObject::SuperData::link<QWaylandCompositorExtensionTemplate<QWaylandQtTextInputMethod>::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN25QWaylandQtTextInputMethodE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN25QWaylandQtTextInputMethodE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN25QWaylandQtTextInputMethodE_t>.metaTypes,
    nullptr
} };

void QWaylandQtTextInputMethod::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QWaylandQtTextInputMethod *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->updateInputMethod((*reinterpret_cast<std::add_pointer_t<Qt::InputMethodQueries>>(_a[1]))); break;
        case 1: _t->surfaceEnabled((*reinterpret_cast<std::add_pointer_t<QWaylandSurface*>>(_a[1]))); break;
        case 2: _t->surfaceDisabled((*reinterpret_cast<std::add_pointer_t<QWaylandSurface*>>(_a[1]))); break;
        case 3: _t->sendVisibleChanged(); break;
        case 4: _t->sendKeyboardRectangleChanged(); break;
        case 5: _t->sendInputDirectionChanged(); break;
        case 6: _t->sendLocaleChanged(); break;
        case 7: _t->focusSurfaceDestroyed(); break;
        default: ;
        }
    }
    if (_c == QMetaObject::IndexOfMethod) {
        if (QtMocHelpers::indexOfMethod<void (QWaylandQtTextInputMethod::*)(Qt::InputMethodQueries )>(_a, &QWaylandQtTextInputMethod::updateInputMethod, 0))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWaylandQtTextInputMethod::*)(QWaylandSurface * )>(_a, &QWaylandQtTextInputMethod::surfaceEnabled, 1))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWaylandQtTextInputMethod::*)(QWaylandSurface * )>(_a, &QWaylandQtTextInputMethod::surfaceDisabled, 2))
            return;
    }
}

const QMetaObject *QWaylandQtTextInputMethod::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QWaylandQtTextInputMethod::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN25QWaylandQtTextInputMethodE_t>.strings))
        return static_cast<void*>(this);
    return QWaylandCompositorExtensionTemplate<QWaylandQtTextInputMethod>::qt_metacast(_clname);
}

int QWaylandQtTextInputMethod::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QWaylandCompositorExtensionTemplate<QWaylandQtTextInputMethod>::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 8)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 8;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 8)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 8;
    }
    return _id;
}

// SIGNAL 0
void QWaylandQtTextInputMethod::updateInputMethod(Qt::InputMethodQueries _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 0, nullptr, _t1);
}

// SIGNAL 1
void QWaylandQtTextInputMethod::surfaceEnabled(QWaylandSurface * _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 1, nullptr, _t1);
}

// SIGNAL 2
void QWaylandQtTextInputMethod::surfaceDisabled(QWaylandSurface * _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 2, nullptr, _t1);
}
QT_WARNING_POP

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 154
inline QWaylandQtTextInputMethod::QWaylandQtTextInputMethod(QWaylandObject *container, QWaylandCompositor *compositor)
    : QWaylandCompositorExtensionTemplate(container, *new QWaylandQtTextInputMethodPrivate(compositor))
{
    connect(&d_func()->focusDestroyListener, &QWaylandDestroyListener::fired,
            this, &QWaylandQtTextInputMethod::focusSurfaceDestroyed);

    connect(qGuiApp->inputMethod(), &QInputMethod::visibleChanged, this, &QWaylandQtTextInputMethod::sendVisibleChanged);
    connect(qGuiApp->inputMethod(), &QInputMethod::keyboardRectangleChanged, this, &QWaylandQtTextInputMethod::sendKeyboardRectangleChanged);
    connect(qGuiApp->inputMethod(), &QInputMethod::inputDirectionChanged, this, &QWaylandQtTextInputMethod::sendInputDirectionChanged);
    connect(qGuiApp->inputMethod(), &QInputMethod::localeChanged, this, &QWaylandQtTextInputMethod::sendLocaleChanged);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 167
QWaylandQtTextInputMethod::~QWaylandQtTextInputMethod()
{
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 171
inline void QWaylandQtTextInputMethod::focusSurfaceDestroyed()
{
    Q_D(QWaylandQtTextInputMethod);
    d->focusDestroyListener.reset();
    d->waitingForSync = false;
    d->resource = nullptr;
    d->focusedSurface = nullptr;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 180
inline QWaylandSurface *QWaylandQtTextInputMethod::focusedSurface() const
{
    Q_D(const QWaylandQtTextInputMethod);
    return d->focusedSurface;
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 186
inline QVariant QWaylandQtTextInputMethod::inputMethodQuery(Qt::InputMethodQuery property, QVariant argument) const
{
    Q_D(const QWaylandQtTextInputMethod);
    switch (property) {
    case Qt::ImHints:
        return int(d->hints);
    case Qt::ImCursorRectangle:
        return d->cursorRectangle;
    case Qt::ImCursorPosition:
        return d->cursorPosition;
    case Qt::ImSurroundingText:
        return d->surroundingText;
    case Qt::ImAbsolutePosition:
        return d->absolutePosition;
    case Qt::ImCurrentSelection:
        return d->surroundingText.mid(qMin(d->cursorPosition, d->anchorPosition),
                                      qAbs(d->anchorPosition - d->cursorPosition));
    case Qt::ImAnchorPosition:
        return d->anchorPosition;
    case Qt::ImTextAfterCursor:
        if (argument.isValid())
            return d->surroundingText.mid(d->cursorPosition, argument.toInt());
        return d->surroundingText.mid(d->cursorPosition);
    case Qt::ImTextBeforeCursor:
        if (argument.isValid())
            return d->surroundingText.left(d->cursorPosition).right(argument.toInt());
        return d->surroundingText.left(d->cursorPosition);
    case Qt::ImPreferredLanguage:
        return d->preferredLanguage;

    default:
        return QVariant();
    }
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 221
inline void QWaylandQtTextInputMethod::sendKeyEvent(QKeyEvent *event)
{
    Q_D(QWaylandQtTextInputMethod);
    if (d->resource == nullptr || d->resource->handle == nullptr)
        return;

    d->send_key(d->resource->handle,
                int(event->type()),
                event->key(),
                event->modifiers(),
                event->isAutoRepeat(),
                event->count(),
                event->nativeScanCode(),
                event->nativeVirtualKey(),
                event->nativeModifiers(),
                event->text());
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 239
inline void QWaylandQtTextInputMethod::sendInputMethodEvent(QInputMethodEvent *event)
{
    Q_D(QWaylandQtTextInputMethod);
    if (d->resource == nullptr || d->resource->handle == nullptr || d->compositor == nullptr)
        return;

    if (d->updatingQueries != 0) {
        qCWarning(cuteLcQtTextInputMethod) << "Input method event sent while client is updating. Ignored.";
        return;
    }

    Q_ASSERT(!d->waitingForSync);

    QString oldSurroundText = d->surroundingText;
    int oldCursorPosition = d->cursorPosition;
    int oldAnchorPosition = d->anchorPosition;
    int oldAbsolutePosition = d->absolutePosition;
    QRect oldCursorRectangle = d->cursorRectangle;
    QString oldPreferredLanguage = d->preferredLanguage;
    Qt::InputMethodHints oldHints = d->hints;

    uint serial = d->compositor->nextSerial(); // ### Not needed if we block on this?
    d->send_start_input_method_event(d->resource->handle, serial, d->surroundingTextOffset);
    for (const QInputMethodEvent::Attribute &attribute : event->attributes()) {
        switch (attribute.type) {
        case QInputMethodEvent::TextFormat:
        {
            auto properties = attribute.value.value<QTextFormat>().properties();
            if (properties.size() != 2 || properties.firstKey() != QTextFormat::FontUnderline || properties.lastKey() != QTextFormat::TextUnderlineStyle) {
                qCWarning(cuteLcQtTextInputMethod()) << "Only underline text formats currently supported";
            }

            d->send_input_method_event_attribute(d->resource->handle,
                                                 serial,
                                                 attribute.type,
                                                 attribute.start,
                                                 attribute.length,
                                                 QString());
            break;
        }
        case QInputMethodEvent::Cursor:
            d->cursorPosition = attribute.start;
            d->send_input_method_event_attribute(d->resource->handle,
                                                 serial,
                                                 attribute.type,
                                                 attribute.start,
                                                 attribute.length,
                                                 attribute.value.typeId() == QMetaType::QColor ? attribute.value.value<QColor>().name() : QString());
            break;
        case QInputMethodEvent::Language: // ### What is the type of value? Is it string?
            Q_FALLTHROUGH();
        case QInputMethodEvent::Ruby:
            d->send_input_method_event_attribute(d->resource->handle,
                                                 serial,
                                                 attribute.type,
                                                 attribute.start,
                                                 attribute.length,
                                                 attribute.value.toString());
            break;
        case QInputMethodEvent::Selection:
            d->send_input_method_event_attribute(d->resource->handle,
                                                 serial,
                                                 attribute.type,
                                                 attribute.start,
                                                 attribute.length,
                                                 QString());
            break;
        case QInputMethodEvent::MimeData:
            qCWarning(cuteLcQtTextInputMethod())
                << "Ignoring QInputMethodEvent::MimeData";
            continue;
        }
    }

    d->waitingForSync = true;
    d->send_end_input_method_event(d->resource->handle,
                                   serial,
                                   event->commitString(),
                                   event->preeditString(),
                                   event->replacementStart(),
                                   event->replacementLength());

    static const qint64 acknowledgeTimeoutMs = qEnvironmentVariable("QT_WAYLAND_QTTEXTINPUTMETHOD_TIMEOUT",
                                                                    QLatin1String("1000")).toInt();
    QElapsedTimer timer;
    timer.start();
    while (d->waitingForSync) {
        if (acknowledgeTimeoutMs > 0 && timer.hasExpired(acknowledgeTimeoutMs)) {
            qCWarning(cuteLcQtTextInputMethod)
                    << "Timed out waiting for acknowledge_input_method()";
            d->waitingForSync = false;
            break;
        }
        d->compositor->processWaylandEvents();
        // We might get into a situation where the client is waiting for us to
        // until we confirm the frame is rendered until that he cannot answer
        // our input events.
        QCoreApplication::processEvents();
    }

    Qt::InputMethodQueries queries;
    if (d->surroundingText != oldSurroundText)
        queries |= Qt::ImSurroundingText;
    if (d->cursorPosition != oldCursorPosition)
        queries |= Qt::ImCursorPosition;
    if (d->anchorPosition != oldAnchorPosition)
        queries |= Qt::ImAnchorPosition;
    if (d->absolutePosition != oldAbsolutePosition)
        queries |= Qt::ImAbsolutePosition;
    if (d->cursorRectangle != oldCursorRectangle)
        queries |= Qt::ImCursorRectangle;
    if (d->preferredLanguage != oldPreferredLanguage)
        queries |= Qt::ImPreferredLanguage;
    if (d->hints != oldHints)
        queries |= Qt::ImHints;
    if (queries != 0)
        emit updateInputMethod(queries);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 358
inline bool QWaylandQtTextInputMethod::isSurfaceEnabled(QWaylandSurface *surface) const
{
    Q_D(const QWaylandQtTextInputMethod);
    return d->enabledSurfaces.values().contains(surface);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 364
inline void QWaylandQtTextInputMethod::setFocus(QWaylandSurface *surface)
{
    Q_D(QWaylandQtTextInputMethod);

    QWaylandQtTextInputMethodPrivate::Resource *resource = surface != nullptr ? d->resourceMap().value(surface->waylandClient()) : nullptr;
    if (d->resource == resource && d->focusedSurface == surface) // same client, same surface
        return;

    if (d->resource != nullptr && d->focusedSurface != nullptr) {
        d->send_leave(d->resource->handle, d->focusedSurface->resource());
        d->focusDestroyListener.reset();
    }

    d->resource = resource;
    d->focusedSurface = surface;

    if (d->resource != nullptr && d->focusedSurface != nullptr) {
        d->surroundingText.clear();
        d->cursorPosition = 0;
        d->anchorPosition = 0;
        d->absolutePosition = 0;
        d->cursorRectangle = QRect();
        d->preferredLanguage.clear();
        d->hints = Qt::InputMethodHints();
        d->send_enter(d->resource->handle, d->focusedSurface->resource());
        sendInputDirectionChanged();
        sendLocaleChanged();
        sendInputDirectionChanged();
        d->focusDestroyListener.listenForDestruction(surface->resource());
        if (d->inputPanelVisible && d->enabledSurfaces.values().contains(surface))
            qGuiApp->inputMethod()->show();
    }
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 398
inline void QWaylandQtTextInputMethod::sendLocaleChanged()
{
    Q_D(QWaylandQtTextInputMethod);
    if (d->resource == nullptr || d->resource->handle == nullptr)
        return;

    d->send_locale_changed(d->resource->handle, qGuiApp->inputMethod()->locale().bcp47Name());
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 407
inline void QWaylandQtTextInputMethod::sendInputDirectionChanged()
{
    Q_D(QWaylandQtTextInputMethod);
    if (d->resource == nullptr || d->resource->handle == nullptr)
        return;

    d->send_input_direction_changed(d->resource->handle, int(qGuiApp->inputMethod()->inputDirection()));
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 416
inline void QWaylandQtTextInputMethod::sendKeyboardRectangleChanged()
{
    Q_D(QWaylandQtTextInputMethod);
    if (d->resource == nullptr || d->resource->handle == nullptr)
        return;

    QRectF keyboardRectangle = qGuiApp->inputMethod()->keyboardRectangle();
    d->send_keyboard_rectangle_changed(d->resource->handle,
                                       wl_fixed_from_double(keyboardRectangle.x()),
                                       wl_fixed_from_double(keyboardRectangle.y()),
                                       wl_fixed_from_double(keyboardRectangle.width()),
                                       wl_fixed_from_double(keyboardRectangle.height()));
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 430
inline void QWaylandQtTextInputMethod::sendVisibleChanged()
{
    Q_D(QWaylandQtTextInputMethod);
    if (d->resource == nullptr || d->resource->handle == nullptr)
        return;

    d->send_visible_changed(d->resource->handle, int(qGuiApp->inputMethod()->isVisible()));
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 439
inline void QWaylandQtTextInputMethod::add(::wl_client *client, uint32_t id, int version)
{
    Q_D(QWaylandQtTextInputMethod);
    d->add(client, id, version);
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 445
inline const struct wl_interface *QWaylandQtTextInputMethod::interface()
{
    return QWaylandQtTextInputMethodPrivate::interface();
}

//  from ../qtwayland/src/compositor/extensions/qwaylandqttextinputmethod.cpp, line 450
inline QByteArray QWaylandQtTextInputMethod::interfaceName()
{
    return QWaylandQtTextInputMethodPrivate::interfaceName();
}

QT_END_NAMESPACE
//  -----------------------------------------------------------------------

//  The rituals of the cute QWaylandQtTextInputMethod, written by hand on
//  2026-12-06. Each runs the function of Qt's own code above, as the
//  generated rituals run Qt's functions; the class whole here, its
//  functions run on any QWaylandQtTextInputMethod, one Qt's library made
//  as well as one made below.

//  QWaylandQtTextInputMethod::QWaylandQtTextInputMethod(QWaylandObject
//      *container, QWaylandCompositor *compositor): written by hand on
//  2026-12-06. The object is of the class as made here, with the
//  meta-object of moc's output above: a second one beside Qt's, so
//  'qobject_cast' in Qt's library, as 'findIn' there, does not take it.
extern "C" Q_DECL_EXPORT
QWaylandQtTextInputMethod *ritual_cute_qt_text_input_method_new(
    QWaylandObject *container,
    QWaylandCompositor *compositor) {
  return new QWaylandQtTextInputMethod(container, compositor);
}

//  void QWaylandQtTextInputMethod::add(::wl_client *client, uint32_t id,
//      int version): written by hand on 2026-12-06.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_add(
    QWaylandQtTextInputMethod *self,
    ::wl_client *client,
    unsigned int id,
    int version) {
  self->add(client, uint32_t(id), version);
}

//  void QWaylandQtTextInputMethod::focusSurfaceDestroyed(): written by hand
//  on 2026-12-06; Qt's private slot.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_focus_surface_destroyed(
    QWaylandQtTextInputMethod *self) {
  self->focusSurfaceDestroyed();
}

//  QWaylandSurface *QWaylandQtTextInputMethod::focusedSurface() const:
//  written by hand on 2026-12-06.
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_cute_qt_text_input_method_focused_surface(
    const QWaylandQtTextInputMethod *self) {
  return self->focusedSurface();
}

//  QVariant QWaylandQtTextInputMethod::inputMethodQuery(Qt::InputMethodQuery
//      property, QVariant argument) const: written by hand on 2026-12-06.
//  The member of the enum comes as its number, an unsigned one, since
//  Qt's 'ImQueryAll' is 0xffffffff; the QVariant Python gives stays its
//  own, and the copy Qt gives back is Python's.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_qt_text_input_method_input_method_query(
    const QWaylandQtTextInputMethod *self,
    unsigned int property,
    const QVariant *argument) {
  return new QVariant(self->inputMethodQuery(
      static_cast<Qt::InputMethodQuery>(property), *argument));
}

//  const struct wl_interface *QWaylandQtTextInputMethod::interface():
//  written by hand on 2026-12-06.
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_cute_qt_text_input_method_interface() {
  return QWaylandQtTextInputMethod::interface();
}

//  QByteArray QWaylandQtTextInputMethod::interfaceName(): written by hand
//  on 2026-12-06. The copy Qt gives back is Python's.
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_qt_text_input_method_interface_name() {
  return new QByteArray(QWaylandQtTextInputMethod::interfaceName());
}

//  bool QWaylandQtTextInputMethod::isSurfaceEnabled(QWaylandSurface
//      *surface) const: written by hand on 2026-12-06.
extern "C" Q_DECL_EXPORT
bool ritual_cute_qt_text_input_method_is_surface_enabled(
    const QWaylandQtTextInputMethod *self,
    QWaylandSurface *surface) {
  return self->isSurfaceEnabled(surface);
}

//  void QWaylandQtTextInputMethod::sendInputDirectionChanged(): written by
//  hand on 2026-12-06; Qt's private slot.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_send_input_direction_changed(
    QWaylandQtTextInputMethod *self) {
  self->sendInputDirectionChanged();
}

//  void QWaylandQtTextInputMethod::sendInputMethodEvent(QInputMethodEvent
//      *event): written by hand on 2026-12-06. Qt reads the event during
//  the call only.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_send_input_method_event(
    QWaylandQtTextInputMethod *self,
    QInputMethodEvent *event) {
  self->sendInputMethodEvent(event);
}

//  void QWaylandQtTextInputMethod::sendKeyEvent(QKeyEvent *event): written
//  by hand on 2026-12-06. Qt reads the event during the call only.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_send_key_event(
    QWaylandQtTextInputMethod *self,
    QKeyEvent *event) {
  self->sendKeyEvent(event);
}

//  void QWaylandQtTextInputMethod::sendKeyboardRectangleChanged(): written
//  by hand on 2026-12-06; Qt's private slot.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_send_keyboard_rectangle_changed(
    QWaylandQtTextInputMethod *self) {
  self->sendKeyboardRectangleChanged();
}

//  void QWaylandQtTextInputMethod::sendLocaleChanged(): written by hand on
//  2026-12-06; Qt's private slot.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_send_locale_changed(
    QWaylandQtTextInputMethod *self) {
  self->sendLocaleChanged();
}

//  void QWaylandQtTextInputMethod::sendVisibleChanged(): written by hand on
//  2026-12-06; Qt's private slot.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_send_visible_changed(
    QWaylandQtTextInputMethod *self) {
  self->sendVisibleChanged();
}

//  void QWaylandQtTextInputMethod::setFocus(QWaylandSurface *surface):
//  written by hand on 2026-12-06.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_set_focus(
    QWaylandQtTextInputMethod *self,
    QWaylandSurface *surface) {
  self->setFocus(surface);
}

//  void QWaylandQtTextInputMethod::surfaceDisabled(QWaylandSurface
//      *surface), void QWaylandQtTextInputMethod::surfaceEnabled(
//      QWaylandSurface *surface) and void
//      QWaylandQtTextInputMethod::updateInputMethod(Qt::InputMethodQueries
//      queries): written by hand on 2026-12-07. Each emits its signal by
//  the function moc writes for it, above, as Qt's own code emits it
//  ('emit q->surfaceEnabled(waylandSurface)'). That function names the
//  meta-object above, and an object Qt made has the one in Qt's library;
//  both are built on the same QWaylandCompositorExtension of Qt's
//  library, so the signal has the same number in both, and the one
//  emitted is the object's own whichever it has. The join of the members
//  of Qt::InputMethodQuery comes as its number, an unsigned one, since
//  Qt's 'ImQueryAll' is 0xffffffff, and is made the QFlags again as it is.
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_surface_disabled(
    QWaylandQtTextInputMethod *self,
    QWaylandSurface *surface) {
  self->surfaceDisabled(surface);
}

extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_surface_enabled(
    QWaylandQtTextInputMethod *self,
    QWaylandSurface *surface) {
  self->surfaceEnabled(surface);
}

extern "C" Q_DECL_EXPORT
void ritual_cute_qt_text_input_method_update_input_method(
    QWaylandQtTextInputMethod *self,
    unsigned int queries) {
  self->updateInputMethod(Qt::InputMethodQueries::fromInt(
      static_cast<Qt::InputMethodQueries::Int>(queries)));
}

//  QString QWaylandQtTextInputMethod::tr(const char *s, const char *c, int
//      n): written by hand on 2026-12-07. The 'tr' the macro Q_OBJECT
//  writes into the class asks the meta-object above to translate; Qt's
//  'QMetaObject::tr', which Qt's library offers, translates in the
//  context of the name of the class, 'QWaylandQtTextInputMethod', the
//  same in that meta-object as in Qt's own. The copy Qt gives back is
//  Python's.
extern "C" Q_DECL_EXPORT
QString *ritual_cute_qt_text_input_method_tr(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQtTextInputMethod::tr(s, c, n));
}

#endif  // __has_include(<wayland-server-core.h>)
