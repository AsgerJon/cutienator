//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(QWindow *w, ulong time,
//      QEvent::Type t, int k, Qt::KeyboardModifiers mods, const QString
//      &text, bool autorep, ushort count, const QInputDevice *device)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::KeyEvent *ritual_ZN29QWindowSystemInterfacePrivate8KeyEventC1EP7QWindowmN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEERK7QStringbtPK12QInputDevice(
    QWindow *w,
    ulong time,
    QEvent::Type t,
    int k,
    int mods,
    const QString *text,
    bool autorep,
    ushort count,
    const QInputDevice *device) {
  return new QWindowSystemInterfacePrivate::KeyEvent(
      w,
      time,
      t,
      k,
      QFlags<Qt::KeyboardModifier>::fromInt(mods),
      *text,
      autorep,
      count,
      device);
}

//  QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(QWindow *w, ulong time,
//      QEvent::Type t, int k, Qt::KeyboardModifiers mods, quint32 nativeSC,
//      quint32 nativeVK, quint32 nativeMods, const QString &text, bool
//      autorep, ushort count, const QInputDevice *device)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::KeyEvent *ritual_ZN29QWindowSystemInterfacePrivate8KeyEventC1EP7QWindowmN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEEjjjRK7QStringbtPK12QInputDevice(
    QWindow *w,
    ulong time,
    QEvent::Type t,
    int k,
    int mods,
    quint32 nativeSC,
    quint32 nativeVK,
    quint32 nativeMods,
    const QString *text,
    bool autorep,
    ushort count,
    const QInputDevice *device) {
  return new QWindowSystemInterfacePrivate::KeyEvent(
      w,
      time,
      t,
      k,
      QFlags<Qt::KeyboardModifier>::fromInt(mods),
      nativeSC,
      nativeVK,
      nativeMods,
      *text,
      autorep,
      count,
      device);
}

//  QWindowSystemInterfacePrivate::KeyEvent::~KeyEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate8KeyEventD1Ev(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(const
//      QWindowSystemInterfacePrivate::KeyEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::KeyEvent *ritual_ZN29QWindowSystemInterfacePrivate8KeyEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::KeyEvent *other) {
  return new QWindowSystemInterfacePrivate::KeyEvent(*other);
}

//  reads the data member const QInputDevice *
//      QWindowSystemInterfacePrivate::KeyEvent::source
extern "C" Q_DECL_EXPORT
const QInputDevice *ritual_get_29QWindowSystemInterfacePrivate8KeyEvent6source(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->source;
}

//  writes the data member const QInputDevice *
//      QWindowSystemInterfacePrivate::KeyEvent::source
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent6source(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    const QInputDevice *value) {
  self->source = value;
}

//  reads the data member int QWindowSystemInterfacePrivate::KeyEvent::key
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate8KeyEvent3key(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->key;
}

//  writes the data member int QWindowSystemInterfacePrivate::KeyEvent::key
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent3key(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    int value) {
  self->key = value;
}

//  reads the data member QString
//      QWindowSystemInterfacePrivate::KeyEvent::unicode
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QWindowSystemInterfacePrivate8KeyEvent7unicode(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return new QString(self->unicode);
}

//  writes the data member QString
//      QWindowSystemInterfacePrivate::KeyEvent::unicode
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent7unicode(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    const QString *value) {
  self->unicode = *value;
}

//  reads the data member bool
//      QWindowSystemInterfacePrivate::KeyEvent::repeat
extern "C" Q_DECL_EXPORT
bool ritual_get_29QWindowSystemInterfacePrivate8KeyEvent6repeat(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->repeat;
}

//  writes the data member bool
//      QWindowSystemInterfacePrivate::KeyEvent::repeat
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent6repeat(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    bool value) {
  self->repeat = value;
}

//  reads the data member ushort
//      QWindowSystemInterfacePrivate::KeyEvent::repeatCount
extern "C" Q_DECL_EXPORT
ushort ritual_get_29QWindowSystemInterfacePrivate8KeyEvent11repeatCount(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->repeatCount;
}

//  writes the data member ushort
//      QWindowSystemInterfacePrivate::KeyEvent::repeatCount
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent11repeatCount(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    ushort value) {
  self->repeatCount = value;
}

//  reads the data member QEvent::Type
//      QWindowSystemInterfacePrivate::KeyEvent::keyType
extern "C" Q_DECL_EXPORT
QEvent::Type ritual_get_29QWindowSystemInterfacePrivate8KeyEvent7keyType(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->keyType;
}

//  writes the data member QEvent::Type
//      QWindowSystemInterfacePrivate::KeyEvent::keyType
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent7keyType(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    QEvent::Type value) {
  self->keyType = value;
}

//  reads the data member quint32
//      QWindowSystemInterfacePrivate::KeyEvent::nativeScanCode
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29QWindowSystemInterfacePrivate8KeyEvent14nativeScanCode(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->nativeScanCode;
}

//  writes the data member quint32
//      QWindowSystemInterfacePrivate::KeyEvent::nativeScanCode
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent14nativeScanCode(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    quint32 value) {
  self->nativeScanCode = value;
}

//  reads the data member quint32
//      QWindowSystemInterfacePrivate::KeyEvent::nativeVirtualKey
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29QWindowSystemInterfacePrivate8KeyEvent16nativeVirtualKey(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->nativeVirtualKey;
}

//  writes the data member quint32
//      QWindowSystemInterfacePrivate::KeyEvent::nativeVirtualKey
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent16nativeVirtualKey(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    quint32 value) {
  self->nativeVirtualKey = value;
}

//  reads the data member quint32
//      QWindowSystemInterfacePrivate::KeyEvent::nativeModifiers
extern "C" Q_DECL_EXPORT
quint32 ritual_get_29QWindowSystemInterfacePrivate8KeyEvent15nativeModifiers(
    QWindowSystemInterfacePrivate::KeyEvent *self) {
  return self->nativeModifiers;
}

//  writes the data member quint32
//      QWindowSystemInterfacePrivate::KeyEvent::nativeModifiers
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate8KeyEvent15nativeModifiers(
    QWindowSystemInterfacePrivate::KeyEvent *self,
    quint32 value) {
  self->nativeModifiers = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::KeyEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_KeyEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::KeyEvent>());
}
