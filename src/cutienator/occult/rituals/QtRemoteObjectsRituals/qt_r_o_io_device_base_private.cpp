//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qconnectionfactories_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qconnectionfactories_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QtROIoDeviceBasePrivate that Python can take functions over in. Every QtROIoDeviceBasePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQtROIoDeviceBasePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQtROIoDeviceBasePrivate : public QtROIoDeviceBasePrivate {
public:
  using QtROIoDeviceBasePrivate::QtROIoDeviceBasePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQtROIoDeviceBasePrivateCall0 cuteCall = reinterpret_cast<CuteQtROIoDeviceBasePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QDataStream &QtROIoDeviceBasePrivate::stream()
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZN23QtROIoDeviceBasePrivate6streamEv(
    QtROIoDeviceBasePrivate *self) {
  return &(self->stream());
}

//  QtROIoDeviceBase *QtROIoDeviceBasePrivate::q_func()
extern "C" Q_DECL_EXPORT
QtROIoDeviceBase *ritual_ZN23QtROIoDeviceBasePrivate6q_funcEv(
    QtROIoDeviceBasePrivate *self) {
  return self->q_func();
}

//  const QtROIoDeviceBase *QtROIoDeviceBasePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QtROIoDeviceBase *ritual_ZNK23QtROIoDeviceBasePrivate6q_funcEv(
    const QtROIoDeviceBasePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QtROIoDeviceBasePrivate::m_isClosing
extern "C" Q_DECL_EXPORT
bool ritual_get_23QtROIoDeviceBasePrivate11m_isClosing(
    QtROIoDeviceBasePrivate *self) {
  return self->m_isClosing;
}

//  writes the data member bool QtROIoDeviceBasePrivate::m_isClosing
extern "C" Q_DECL_EXPORT
void ritual_set_23QtROIoDeviceBasePrivate11m_isClosing(
    QtROIoDeviceBasePrivate *self,
    bool value) {
  self->m_isClosing = value;
}

//  reads the data member quint32 QtROIoDeviceBasePrivate::m_curReadSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QtROIoDeviceBasePrivate13m_curReadSize(
    QtROIoDeviceBasePrivate *self) {
  return self->m_curReadSize;
}

//  writes the data member quint32 QtROIoDeviceBasePrivate::m_curReadSize
extern "C" Q_DECL_EXPORT
void ritual_set_23QtROIoDeviceBasePrivate13m_curReadSize(
    QtROIoDeviceBasePrivate *self,
    quint32 value) {
  self->m_curReadSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QSet<QString>
//      QtROIoDeviceBasePrivate::m_remoteObjects
extern "C" Q_DECL_EXPORT
QSet<QString> *ritual_get_23QtROIoDeviceBasePrivate15m_remoteObjects(
    QtROIoDeviceBasePrivate *self) {
  return &self->m_remoteObjects;
}

//  writes the data member QSet<QString>
//      QtROIoDeviceBasePrivate::m_remoteObjects
extern "C" Q_DECL_EXPORT
void ritual_set_23QtROIoDeviceBasePrivate15m_remoteObjects(
    QtROIoDeviceBasePrivate *self,
    const QSet<QString> *value) {
  self->m_remoteObjects = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQtROIoDeviceBasePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtROIoDeviceBasePrivate(
    QtROIoDeviceBasePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtROIoDeviceBasePrivate *>(self)->take(key, call);
}
