//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandinputmethodcontrol.h, Qt 6.12.0. Edited by
//  hand on 2026-11-26: moc's output for 'QWaylandInputMethodControl' is
//  pasted in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 4 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again. Edited by hand on 2026-12-07: Qt's own code of the
//  constructor, 'inputMethodQuery', 'inputMethodEvent', and 'setSurface',
//  with what it calls of the three text inputs, copied under
//  '__has_include(<wayland-server-core.h>)', and 5 rituals over it:
//  ritual_cute_input_method_control_new, _input_method_event,
//  _input_method_query, _set_surface and _update_text_input, each name after
//  the first with 'ritual_cute_input_method_control' before it. Kept as it
//  is when the generator runs again. Taken out by hand on 2026-12-08 (his
//  decision of the day, Qt's public API alone):
//  ritual_cute_input_method_control_default_seat_changed, for a function Qt
//  declares private; Qt's code of it stays, as the constructor copied here
//  connects to it.
//  Put back by hand on 2026-12-08 late evening, on his word ('please
//  implement those four mentioned wayland things'), after a few hours on
//  Qt's public API alone, which left the class without its own functions:
//  Qt's library exports nothing of it, so the copied code stands on Qt's
//  private headers, by his allowance of Qt's private parts where something
//  important needs them. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-13 (the ledger's P62): the Cute++ class
//  CuteQWaylandInputMethodControl and its take ritual, as RitualGenerator
//  writes them now, after moc's output, which they lean on; and
//  ritual_cute_input_method_control_new makes an object of the Cute++
//  class. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-26 (the ledger's P347): the method list.
#include <QtGui/qtguiglobal.h>
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#if QT_CONFIG(im)
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandinputmethodcontrol.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtWaylandCompositor/qwaylandinputmethodcontrol.h>
#include <QtWaylandCompositor/private/qwaylandinputmethodcontrol_p.h>
#include <QtWaylandCompositor/qwaylandcompositor.h>
#include <QtWaylandCompositor/qwaylandseat.h>
#include <QtWaylandCompositor/qwaylandsurface.h>
#include <QtWaylandCompositor/qwaylandview.h>
#include <QtWaylandCompositor/qwaylandtextinput.h>
#include <QtWaylandCompositor/qwaylandtextinputv3.h>
#include <QtWaylandCompositor/qwaylandqttextinputmethod.h>
#include <QtGui/QInputMethodEvent>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtWaylandCompositor__QWaylandInputMethodControl.cpp, line 1, as moc:QWaylandInputMethodControl
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN26QWaylandInputMethodControlE_t {};
} // unnamed namespace

template <> constexpr inline auto QWaylandInputMethodControl::qt_create_metaobjectdata<qt_meta_tag_ZN26QWaylandInputMethodControlE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QWaylandInputMethodControl",
        "enabledChanged",
        "",
        "enabled",
        "updateInputMethod",
        "Qt::InputMethodQueries",
        "queries"
    };

    QtMocHelpers::UintData qt_methods {
        // Signal 'enabledChanged'
        QtMocHelpers::SignalData<void(bool)>(1, 2, QMC::AccessPublic, QMetaType::Void, {{
            { QMetaType::Bool, 3 },
        }}),
        // Signal 'updateInputMethod'
        QtMocHelpers::SignalData<void(Qt::InputMethodQueries)>(4, 2, QMC::AccessPublic, QMetaType::Void, {{
            { 0x80000000 | 5, 6 },
        }}),
    };
    QtMocHelpers::UintData qt_properties {
        // property 'enabled'
        QtMocHelpers::PropertyData<bool>(3, QMetaType::Bool, QMC::DefaultPropertyFlags | QMC::Writable | QMC::StdCppSet, 0),
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QWaylandInputMethodControl, qt_meta_tag_ZN26QWaylandInputMethodControlE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QWaylandInputMethodControl::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN26QWaylandInputMethodControlE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN26QWaylandInputMethodControlE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN26QWaylandInputMethodControlE_t>.metaTypes,
    nullptr
} };

void QWaylandInputMethodControl::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QWaylandInputMethodControl *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->enabledChanged((*reinterpret_cast<std::add_pointer_t<bool>>(_a[1]))); break;
        case 1: _t->updateInputMethod((*reinterpret_cast<std::add_pointer_t<Qt::InputMethodQueries>>(_a[1]))); break;
        default: ;
        }
    }
    if (_c == QMetaObject::IndexOfMethod) {
        if (QtMocHelpers::indexOfMethod<void (QWaylandInputMethodControl::*)(bool )>(_a, &QWaylandInputMethodControl::enabledChanged, 0))
            return;
        if (QtMocHelpers::indexOfMethod<void (QWaylandInputMethodControl::*)(Qt::InputMethodQueries )>(_a, &QWaylandInputMethodControl::updateInputMethod, 1))
            return;
    }
    if (_c == QMetaObject::ReadProperty) {
        void *_v = _a[0];
        switch (_id) {
        case 0: *reinterpret_cast<bool*>(_v) = _t->enabled(); break;
        default: break;
        }
    }
    if (_c == QMetaObject::WriteProperty) {
        void *_v = _a[0];
        switch (_id) {
        case 0: _t->setEnabled(*reinterpret_cast<bool*>(_v)); break;
        default: break;
        }
    }
}

const QMetaObject *QWaylandInputMethodControl::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QWaylandInputMethodControl::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN26QWaylandInputMethodControlE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int QWaylandInputMethodControl::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 2)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 2;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 2)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 2;
    }
    if (_c == QMetaObject::ReadProperty || _c == QMetaObject::WriteProperty
            || _c == QMetaObject::ResetProperty || _c == QMetaObject::BindableProperty
            || _c == QMetaObject::RegisterPropertyMetaType) {
        qt_static_metacall(this, _c, _id, _a);
        _id -= 1;
    }
    return _id;
}

// SIGNAL 0
void QWaylandInputMethodControl::enabledChanged(bool _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 0, nullptr, _t1);
}

// SIGNAL 1
void QWaylandInputMethodControl::updateInputMethod(Qt::InputMethodQueries _t1)
{
    QMetaObject::activate<void>(this, &staticMetaObject, 1, nullptr, _t1);
}
QT_WARNING_POP

//  from ../qtwayland/src/compositor/compositor_api/qwaylandinputmethodcontrol.cpp, line 84, as _ZNK26QWaylandInputMethodControl7enabledEv
inline bool QWaylandInputMethodControl::enabled() const
{
    Q_D(const QWaylandInputMethodControl);

    return d->enabled;
}

//  from ../qtwayland/src/compositor/compositor_api/qwaylandinputmethodcontrol.cpp, line 91, as _ZN26QWaylandInputMethodControl10setEnabledEb
inline void QWaylandInputMethodControl::setEnabled(bool enabled)
{
    Q_D(QWaylandInputMethodControl);

    if (d->enabled == enabled)
        return;

    d->enabled = enabled;
    emit enabledChanged(enabled);
    emit updateInputMethod(Qt::ImQueryInput);
}

//  from ../qtwayland/src/compositor/compositor_api/qwaylandinputmethodcontrol.cpp, line 136, as _ZN26QWaylandInputMethodControl15updateTextInputEv
inline void QWaylandInputMethodControl::updateTextInput()
{
    QWaylandTextInput *textInput = d_func()->textInput();

    if (textInput) {
        connect(textInput, &QWaylandTextInput::surfaceEnabled, this, &QWaylandInputMethodControl::surfaceEnabled, Qt::UniqueConnection);
        connect(textInput, &QWaylandTextInput::surfaceDisabled, this, &QWaylandInputMethodControl::surfaceDisabled, Qt::UniqueConnection);
        connect(textInput, &QWaylandTextInput::updateInputMethod, this, &QWaylandInputMethodControl::updateInputMethod, Qt::UniqueConnection);
    }
}

//  from ../qtwayland/src/compositor/compositor_api/qwaylandinputmethodcontrol.cpp, line 103, as _ZN26QWaylandInputMethodControl14surfaceEnabledEP15QWaylandSurface
inline void QWaylandInputMethodControl::surfaceEnabled(QWaylandSurface *surface)
{
    Q_D(QWaylandInputMethodControl);

    if (surface == d->surface)
        setEnabled(true);
}

//  from ../qtwayland/src/compositor/compositor_api/qwaylandinputmethodcontrol.cpp, line 111, as _ZN26QWaylandInputMethodControl15surfaceDisabledEP15QWaylandSurface
inline void QWaylandInputMethodControl::surfaceDisabled(QWaylandSurface *surface)
{
    Q_D(QWaylandInputMethodControl);

    if (surface == d->surface)
        setEnabled(false);
}
//  -----------------------------------------------------------------------

//  A QWaylandInputMethodControl that Python can take functions over in. Every QWaylandInputMethodControl
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandInputMethodControlCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandInputMethodControlCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandInputMethodControlCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandInputMethodControlCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandInputMethodControlCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandInputMethodControlCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandInputMethodControlCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandInputMethodControl : public QWaylandInputMethodControl {
public:
  using QWaylandInputMethodControl::QWaylandInputMethodControl;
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
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandInputMethodControlCall0 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandInputMethodControlCall1 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandInputMethodControlCall2 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandInputMethodControlCall3 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandInputMethodControlCall4 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandInputMethodControlCall5 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWaylandInputMethodControlCall6 cuteCall = reinterpret_cast<CuteQWaylandInputMethodControlCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandInputMethodControl::metaObject();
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
    return QWaylandInputMethodControl::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandInputMethodControl::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QWaylandInputMethodControl10metaObjectEv(
    const QWaylandInputMethodControl *self) {
  return self->metaObject();
}

//  void *QWaylandInputMethodControl::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QWaylandInputMethodControl11qt_metacastEPKc(
    QWaylandInputMethodControl *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandInputMethodControl::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QWaylandInputMethodControl11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandInputMethodControl *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandInputMethodControl::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QWaylandInputMethodControl2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandInputMethodControl::tr(s, c, n));
}



//  bool QWaylandInputMethodControl::enabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QWaylandInputMethodControl7enabledEv(
    const QWaylandInputMethodControl *self) {
  return self->enabled();
}

//  void QWaylandInputMethodControl::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QWaylandInputMethodControl10setEnabledEb(
    QWaylandInputMethodControl *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  void QWaylandInputMethodControl::enabledChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QWaylandInputMethodControl14enabledChangedEb(
    QWaylandInputMethodControl *self,
    bool enabled) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QWaylandInputMethodControl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "enabledChanged(bool)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "enabledChanged(bool)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&enabled)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QWaylandInputMethodControl::updateInputMethod(Qt::InputMethodQueries
//      queries)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QWaylandInputMethodControl17updateInputMethodE6QFlagsIN2Qt16InputMethodQueryEE(
    QWaylandInputMethodControl *self,
    int queries) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QWaylandInputMethodControl")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "updateInputMethod(Qt::InputMethodQueries)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "updateInputMethod(Qt::InputMethodQueries)");
  Qt::InputMethodQueries value0 = QFlags<Qt::InputMethodQuery>::fromInt(queries);
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&value0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}



#if __has_include(<wayland-server-core.h>)
//  Added by hand on 2026-12-07. Qt's library keeps
//  QWaylandInputMethodControl to itself, and with it QWaylandTextInput,
//  QWaylandTextInputV3 and QWaylandQtTextInputMethod, whose functions the
//  rest of the class's code calls. What QWaylandInputMethodControlPrivate
//  does, finding the text input of each protocol of the seat, Qt's library
//  offers. The 'enabled', 'setEnabled', 'updateTextInput',
//  'surfaceEnabled' and 'surfaceDisabled' Qt wrote are copied further up
//  already. So Qt's own code of the
//  constructor, 'inputMethodQuery', 'inputMethodEvent', 'setSurface' and
//  'defaultSeatChanged' is copied below, with the four functions of each
//  text input it calls; those are the same copies the ritual files of the
//  text inputs hold, which also hold what the moc writes for them, so the
//  signals this code connects are found when Summon links the target file.
//  It stands under '__has_include(<wayland-server-core.h>)', as those do:
//  Qt's private headers it needs include the header of the Wayland server
//  library, which a machine with Qt's kit but without the development
//  headers of that library lacks. Qt's two log categories the code writes
//  to, which Qt's library offers under no name, are made again here as the
//  ritual files of the text inputs make them.
#include <QtWaylandCompositor/private/qwaylandtextinput_p.h>
#include <QtWaylandCompositor/private/qwaylandtextinputv3_p.h>
#include <QtWaylandCompositor/private/qwaylandqttextinputmethod_p.h>
#include <QtWaylandCompositor/qwaylandclient.h>
#include <QtGui/qevent.h>
#include <QtGui/qcolor.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qvariant.h>

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Copied by hand on 2026-12-07. Each function is as Qt wrote it, with
//  the word 'inline' put before it, save the log category of
//  QWaylandQtTextInputMethod's code, which is said by the name its ritual
//  file gives it, 'cuteLcQtTextInputMethod', so that both copies of its
//  code read alike.

//  from ../qtwayland/src/compositor/compositor_api/qwaylandcompositor.cpp,
//  line 76, as the ritual file of QWaylandTextInputV3 makes it
inline const QLoggingCategory &qLcWaylandCompositorTextInput()
{
    static const QLoggingCategory category("qt.waylandcompositor.textinput");
    return category;
}

//  from ../qtwayland/src/compositor/compositor_api/qwaylandcompositor.cpp,
//  line 75, as the ritual file of QWaylandQtTextInputMethod makes it
Q_STATIC_LOGGING_CATEGORY(cuteLcQtTextInputMethod,
                          "qt.waylandcompositor.inputmethods")

//  from qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 564
inline QWaylandSurface *QWaylandTextInput::focus() const
{
    const Q_D(QWaylandTextInput);

    return d->focus;
}

//  from qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 588
inline bool QWaylandTextInput::isSurfaceEnabled(QWaylandSurface *surface) const
{
    const Q_D(QWaylandTextInput);

    return d->enabledSurfaces.values().contains(surface);
}

//  from qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 557
inline QVariant QWaylandTextInput::inputMethodQuery(Qt::InputMethodQuery property, QVariant argument) const
{
    const Q_D(QWaylandTextInput);

    return d->inputMethodQuery(property, argument);
}

//  from qtwayland/src/compositor/extensions/qwaylandtextinput.cpp, line 522
inline void QWaylandTextInput::sendInputMethodEvent(QInputMethodEvent *event)
{
    Q_D(QWaylandTextInput);

    d->sendInputMethodEvent(event);
}

//  from qtwayland/src/compositor/
//  extensions/qwaylandtextinputv3.cpp, line 458
inline QWaylandSurface *QWaylandTextInputV3::focus() const
{
    const Q_D(QWaylandTextInputV3);

    return d->focus;
}

//  from qtwayland/src/compositor/
//  extensions/qwaylandtextinputv3.cpp, line 484
inline bool QWaylandTextInputV3::isSurfaceEnabled(QWaylandSurface *surface) const
{
    qCDebug(qLcWaylandCompositorTextInput) << Q_FUNC_INFO;

    const Q_D(QWaylandTextInputV3);

    return d->enabledSurfaces.values().contains(surface);
}

//  from qtwayland/src/compositor/
//  extensions/qwaylandtextinputv3.cpp, line 451
inline QVariant QWaylandTextInputV3::inputMethodQuery(Qt::InputMethodQuery property, QVariant argument) const
{
    const Q_D(QWaylandTextInputV3);

    return d->inputMethodQuery(property, argument);
}

//  from qtwayland/src/compositor/
//  extensions/qwaylandtextinputv3.cpp, line 437
inline void QWaylandTextInputV3::sendInputMethodEvent(QInputMethodEvent *event)
{
    Q_D(QWaylandTextInputV3);

    d->sendInputMethodEvent(event);
}

//  from qtwayland/src/compositor/
//  extensions/qwaylandqttextinputmethod.cpp, line 180
inline QWaylandSurface *QWaylandQtTextInputMethod::focusedSurface() const
{
    Q_D(const QWaylandQtTextInputMethod);
    return d->focusedSurface;
}

//  from qtwayland/src/compositor/
//  extensions/qwaylandqttextinputmethod.cpp, line 358
inline bool QWaylandQtTextInputMethod::isSurfaceEnabled(QWaylandSurface *surface) const
{
    Q_D(const QWaylandQtTextInputMethod);
    return d->enabledSurfaces.values().contains(surface);
}

//  from qtwayland/src/compositor/
//  extensions/qwaylandqttextinputmethod.cpp, line 186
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

//  from qtwayland/src/compositor/
//  extensions/qwaylandqttextinputmethod.cpp, line 239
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

//  from qtwayland/src/compositor/
//  compositor_api/qwaylandinputmethodcontrol.cpp, line 18
inline QWaylandInputMethodControl::QWaylandInputMethodControl(QWaylandSurface *surface)
    : QObject(*new QWaylandInputMethodControlPrivate(surface), surface)
{
    connect(d_func()->compositor, &QWaylandCompositor::defaultSeatChanged,
            this, &QWaylandInputMethodControl::defaultSeatChanged);

    updateTextInput();

    QWaylandTextInputV3 *textInputV3 = d_func()->textInputV3();
    if (textInputV3) {
        connect(textInputV3, &QWaylandTextInputV3::surfaceEnabled, this, &QWaylandInputMethodControl::surfaceEnabled);
        connect(textInputV3, &QWaylandTextInputV3::surfaceDisabled, this, &QWaylandInputMethodControl::surfaceDisabled);
        connect(textInputV3, &QWaylandTextInputV3::updateInputMethod, this, &QWaylandInputMethodControl::updateInputMethod);
    }

    QWaylandQtTextInputMethod *textInputMethod = d_func()->textInputMethod();
    if (textInputMethod) {
        connect(textInputMethod, &QWaylandQtTextInputMethod::surfaceEnabled, this, &QWaylandInputMethodControl::surfaceEnabled);
        connect(textInputMethod, &QWaylandQtTextInputMethod::surfaceDisabled, this, &QWaylandInputMethodControl::surfaceDisabled);
        connect(textInputMethod, &QWaylandQtTextInputMethod::updateInputMethod, this, &QWaylandInputMethodControl::updateInputMethod);
    }
}

//  from qtwayland/src/compositor/
//  compositor_api/qwaylandinputmethodcontrol.cpp, line 41
inline QVariant QWaylandInputMethodControl::inputMethodQuery(Qt::InputMethodQuery query, QVariant argument) const
{
    Q_D(const QWaylandInputMethodControl);

    QWaylandTextInput *textInput = d->textInput();
    if (textInput != nullptr && textInput->focus() == d->surface)
        return textInput->inputMethodQuery(query, argument);

    QWaylandTextInputV3 *textInputV3 = d->textInputV3();
    if (textInputV3 != nullptr && textInputV3->focus() == d->surface)
        return textInputV3->inputMethodQuery(query, argument);

    QWaylandQtTextInputMethod *textInputMethod = d_func()->textInputMethod();
    if (textInputMethod && textInputMethod->focusedSurface() == d->surface)
        return textInputMethod->inputMethodQuery(query, argument);

    return QVariant();
}

//  from qtwayland/src/compositor/
//  compositor_api/qwaylandinputmethodcontrol.cpp, line 60
inline void QWaylandInputMethodControl::inputMethodEvent(QInputMethodEvent *event)
{
    Q_D(QWaylandInputMethodControl);

    if (QWaylandTextInput *textInput = d->textInput()) {
        textInput->sendInputMethodEvent(event);
    } else if (QWaylandTextInputV3 *textInputV3 = d->textInputV3()) {
        textInputV3->sendInputMethodEvent(event);
    } else if (QWaylandQtTextInputMethod *textInputMethod = d->textInputMethod()) {
        textInputMethod->sendInputMethodEvent(event);
    } else {
        event->ignore();
    }
}

//  from qtwayland/src/compositor/
//  compositor_api/qwaylandinputmethodcontrol.cpp, line 119
inline void QWaylandInputMethodControl::setSurface(QWaylandSurface *surface)
{
    Q_D(QWaylandInputMethodControl);

    if (d->surface == surface)
        return;

    d->surface = surface;

    QWaylandTextInput *textInput = d->textInput();
    QWaylandTextInputV3 *textInputV3 = d->textInputV3();
    QWaylandQtTextInputMethod *textInputMethod = d->textInputMethod();
    setEnabled((textInput && textInput->isSurfaceEnabled(d->surface))
               || (textInputV3 && textInputV3->isSurfaceEnabled(d->surface))
               || (textInputMethod && textInputMethod->isSurfaceEnabled(d->surface)));
}

//  from qtwayland/src/compositor/
//  compositor_api/qwaylandinputmethodcontrol.cpp, line 147
inline void QWaylandInputMethodControl::defaultSeatChanged()
{
    Q_D(QWaylandInputMethodControl);

    disconnect(d->textInput(), nullptr, this, nullptr);
    disconnect(d->textInputV3(), nullptr, this, nullptr);
    disconnect(d->textInputMethod(), nullptr, this, nullptr);

    d->seat = d->compositor->defaultSeat();
    QWaylandTextInput *textInput = d->textInput();
    QWaylandTextInputV3 *textInputV3 = d->textInputV3();
    QWaylandQtTextInputMethod *textInputMethod = d->textInputMethod();

    if (textInput) {
        connect(textInput, &QWaylandTextInput::surfaceEnabled, this, &QWaylandInputMethodControl::surfaceEnabled);
        connect(textInput, &QWaylandTextInput::surfaceDisabled, this, &QWaylandInputMethodControl::surfaceDisabled);
    }

    if (textInputV3) {
        connect(textInputV3, &QWaylandTextInputV3::surfaceEnabled, this, &QWaylandInputMethodControl::surfaceEnabled);
        connect(textInputV3, &QWaylandTextInputV3::surfaceDisabled, this, &QWaylandInputMethodControl::surfaceDisabled);
    }

    if (textInputMethod) {
        connect(textInputMethod, &QWaylandQtTextInputMethod::surfaceEnabled, this, &QWaylandInputMethodControl::surfaceEnabled);
        connect(textInputMethod, &QWaylandQtTextInputMethod::surfaceDisabled, this, &QWaylandInputMethodControl::surfaceDisabled);
    }

    setEnabled((textInput && textInput->isSurfaceEnabled(d->surface))
               || (textInputV3 && textInputV3->isSurfaceEnabled(d->surface))
               || (textInputMethod && textInputMethod->isSurfaceEnabled(d->surface)));
}

//  -----------------------------------------------------------------------

//  Added by hand on 2026-12-07, for 'QWaylandInputMethodControl.__init__':
//  Qt's constructor, on the code above. Qt's code reads the compositor of
//  the surface, and the default seat of that, at once: no surface, or one
//  no compositor has initialized, gives nullptr here and makes nothing,
//  which Python raises for. The surface is the parent of the new object.
extern "C" Q_DECL_EXPORT
QWaylandInputMethodControl *ritual_cute_input_method_control_new(
    QWaylandSurface *surface) {
  if (!surface || !surface->compositor())
    return nullptr;
  return new CuteQWaylandInputMethodControl(surface);
}

//  Added by hand on 2026-12-07, for
//  'QWaylandInputMethodControl.inputMethodEvent': Qt's function, on the
//  code above. Qt reads the event and keeps nothing of it; with no text
//  input it marks the event ignored.
extern "C" Q_DECL_EXPORT
void ritual_cute_input_method_control_input_method_event(
    QWaylandInputMethodControl *self,
    QInputMethodEvent *event) {
  self->inputMethodEvent(event);
}

//  Added by hand on 2026-12-07, for
//  'QWaylandInputMethodControl.inputMethodQuery': Qt's function, on the
//  code above. The QVariant is copied for Python, which removes it.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_input_method_control_input_method_query(
    const QWaylandInputMethodControl *self,
    unsigned int query,
    const QVariant *argument) {
  return new QVariant(self->inputMethodQuery(
      static_cast<Qt::InputMethodQuery>(query), *argument));
}

//  Added by hand on 2026-12-07, for 'QWaylandInputMethodControl.setSurface':
//  Qt's function, on the code above. Qt's code reads the client of the new
//  surface at once, so no surface is refused: false, with nothing done,
//  which Python raises for; else true.
extern "C" Q_DECL_EXPORT
bool ritual_cute_input_method_control_set_surface(
    QWaylandInputMethodControl *self,
    QWaylandSurface *surface) {
  if (!surface)
    return false;
  self->setSurface(surface);
  return true;
}

//  Added by hand on 2026-12-07, for
//  'QWaylandInputMethodControl.updateTextInput': Qt's function, which
//  connects the three signals of the seat's QWaylandTextInput to the
//  control, each once by 'Qt::UniqueConnection'. Qt's library makes the
//  same connections with its own functions, which it keeps to itself, as
//  the slots, and calls its own 'updateTextInput' again each time a client
//  enables the text input: 'Qt::UniqueConnection' cannot tell those from
//  the copies above, so a copy connected beside Qt's own would reach the
//  control twice, now or at the next enable. Reviewed and changed by hand
//  on 2026-12-07: a signal of the text input that reaches the control
//  already, by Qt's connection or a copy's, is left as it is; one that
//  does not is connected as Qt's code connects it. Taking Qt's connection
//  away and making a copy's instead, as written first, left both after the
//  next enable. A name the meta-object of the text input lacks is a
//  mistake here, and ends the process saying so, as the signals above do.
extern "C" Q_DECL_EXPORT
void ritual_cute_input_method_control_update_text_input(
    QWaylandInputMethodControl *self) {
  QWaylandTextInput *textInput = self->d_func()->textInput();
  if (!textInput)
    return;
  const QObjectPrivate *sender = QObjectPrivate::get(textInput);
  const QObject *receiver = self;
  const auto reaches = [&](const char *signature) {
    if (textInput->metaObject()->indexOfSignal(signature) < 0)
      qFatal("cutienator: the meta-object of %s has no %s",
             textInput->metaObject()->className(), signature);
    return sender->receiverList(signature).contains(receiver);
  };
  if (!reaches("surfaceEnabled(QWaylandSurface*)"))
    QObject::connect(textInput, &QWaylandTextInput::surfaceEnabled, self,
                     &QWaylandInputMethodControl::surfaceEnabled,
                     Qt::UniqueConnection);
  if (!reaches("surfaceDisabled(QWaylandSurface*)"))
    QObject::connect(textInput, &QWaylandTextInput::surfaceDisabled, self,
                     &QWaylandInputMethodControl::surfaceDisabled,
                     Qt::UniqueConnection);
  if (!reaches("updateInputMethod(Qt::InputMethodQueries)"))
    QObject::connect(textInput, &QWaylandTextInput::updateInputMethod,
                     self, &QWaylandInputMethodControl::updateInputMethod,
                     Qt::UniqueConnection);
}
#endif  // __has_include(<wayland-server-core.h>)

//  a Python function taken by a CuteQWaylandInputMethodControl, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandInputMethodControl(
    QWaylandInputMethodControl *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandInputMethodControl *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandInputMethodControl, for
//      'QMetaMethod.fromSignal' and 'QMetaObject.staticMetaObject'. By hand on
//      2026-12-26 (the ledger's P347): RitualGenerator writes it only where
//      Python can make an object of the class.
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandInputMethodControl() {
  return &QWaylandInputMethodControl::staticMetaObject;
}

#endif  // QT_CONFIG(im)
