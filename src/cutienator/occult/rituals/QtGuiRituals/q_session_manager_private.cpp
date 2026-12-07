//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qsessionmanager_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_SESSIONMANAGER)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qsessionmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QSessionManagerPrivate that Python can take functions over in. Every QSessionManagerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQSessionManagerPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQSessionManagerPrivate : public QSessionManagerPrivate {
public:
  using QSessionManagerPrivate::QSessionManagerPrivate;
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
      CuteQSessionManagerPrivateCall0 cuteCall = reinterpret_cast<CuteQSessionManagerPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QSessionManagerPrivate::QSessionManagerPrivate(const QString &id, const
//      QString &key)
extern "C" Q_DECL_EXPORT
QSessionManagerPrivate *ritual_ZN22QSessionManagerPrivateC1ERK7QStringS2_(
    const QString *id,
    const QString *key) {
  return new CuteQSessionManagerPrivate(*id, *key);
}

//  QSessionManagerPrivate::~QSessionManagerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSessionManagerPrivateD1Ev(QSessionManagerPrivate *self) {
  delete self;
}

#endif  // !defined(QT_NO_SESSIONMANAGER)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_SESSIONMANAGER)

//  reads the data member QPlatformSessionManager *
//      QSessionManagerPrivate::platformSessionManager
extern "C" Q_DECL_EXPORT
QPlatformSessionManager *ritual_get_22QSessionManagerPrivate22platformSessionManager(
    QSessionManagerPrivate *self) {
  return self->platformSessionManager;
}

//  writes the data member QPlatformSessionManager *
//      QSessionManagerPrivate::platformSessionManager
extern "C" Q_DECL_EXPORT
void ritual_set_22QSessionManagerPrivate22platformSessionManager(
    QSessionManagerPrivate *self,
    QPlatformSessionManager *value) {
  self->platformSessionManager = value;
}

#endif  // !defined(QT_NO_SESSIONMANAGER)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_SESSIONMANAGER)

//  a Python function taken by a CuteQSessionManagerPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSessionManagerPrivate(
    QSessionManagerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSessionManagerPrivate *>(self)->take(key, call);
}

//  the QMetaType of QSessionManagerPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSessionManagerPrivate() {
  return new QMetaType(QMetaType::fromType<QSessionManagerPrivate>());
}

#endif  // !defined(QT_NO_SESSIONMANAGER)
