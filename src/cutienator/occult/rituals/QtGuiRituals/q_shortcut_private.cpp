//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qshortcut_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(shortcut)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(shortcut)
#include <QtGui/qshortcut.h>
#endif
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qshortcut_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QShortcutPrivate that Python can take functions over in. Every QShortcutPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQShortcutPrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQShortcutPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQShortcutPrivate : public QShortcutPrivate {
public:
  using QShortcutPrivate::QShortcutPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QShortcutPrivate15handleWhatsThisEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  bool QShortcutPrivate::handleWhatsThis()
  bool handleWhatsThis() override {
    if (taken[0]) {
      int handled = 0;
      CuteQShortcutPrivateCall0 call = reinterpret_cast<CuteQShortcutPrivateCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QShortcutPrivate::handleWhatsThis();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQShortcutPrivateCall1 call = reinterpret_cast<CuteQShortcutPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QShortcut *QShortcutPrivate::q_func()
extern "C" Q_DECL_EXPORT
QShortcut *ritual_ZN16QShortcutPrivate6q_funcEv(QShortcutPrivate *self) {
  return self->q_func();
}

//  const QShortcut *QShortcutPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QShortcut *ritual_ZNK16QShortcutPrivate6q_funcEv(
    const QShortcutPrivate *self) {
  return self->q_func();
}

//  QShortcutPrivate::QShortcutPrivate()
extern "C" Q_DECL_EXPORT
QShortcutPrivate *ritual_ZN16QShortcutPrivateC1Ev() {
  return new CuteQShortcutPrivate();
}

//  QShortcutMap::ContextMatcher QShortcutPrivate::contextMatcher() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK16QShortcutPrivate14contextMatcherEv(
    const QShortcutPrivate *self) {
  return reinterpret_cast<void *>(self->contextMatcher());
}

//  bool QShortcutPrivate::handleWhatsThis()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QShortcutPrivate15handleWhatsThisEv(QShortcutPrivate *self) {
  return self->handleWhatsThis();
}

//  bool QShortcutPrivate::simpleContextMatcher(QObject *object,
//      Qt::ShortcutContext context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QShortcutPrivate20simpleContextMatcherEP7QObjectN2Qt15ShortcutContextE(
    QObject *object,
    Qt::ShortcutContext context) {
  return QShortcutPrivate::simpleContextMatcher(object, context);
}

//  void QShortcutPrivate::redoGrab(QShortcutMap &map)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QShortcutPrivate8redoGrabER12QShortcutMap(
    QShortcutPrivate *self,
    QShortcutMap *map) {
  self->redoGrab(*map);
}

//  a Python function taken by a CuteQShortcutPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QShortcutPrivate(
    QShortcutPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQShortcutPrivate *>(self)->take(key, call);
}

//  bool QShortcutPrivate::handleWhatsThis()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QShortcutPrivate15handleWhatsThisEv(
    QShortcutPrivate *self) {
  return self->QShortcutPrivate::handleWhatsThis();
}

#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(shortcut)
#include <QtGui/qkeysequence.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QKeySequence> QShortcutPrivate::sc_sequences
extern "C" Q_DECL_EXPORT
QList<QKeySequence> *ritual_get_16QShortcutPrivate12sc_sequences(
    QShortcutPrivate *self) {
  return &self->sc_sequences;
}

//  writes the data member QList<QKeySequence> QShortcutPrivate::sc_sequences
extern "C" Q_DECL_EXPORT
void ritual_set_16QShortcutPrivate12sc_sequences(
    QShortcutPrivate *self,
    const QList<QKeySequence> *value) {
  self->sc_sequences = *value;
}

//  reads the data member QString QShortcutPrivate::sc_whatsthis
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QShortcutPrivate12sc_whatsthis(
    QShortcutPrivate *self) {
  return new QString(self->sc_whatsthis);
}

//  writes the data member QString QShortcutPrivate::sc_whatsthis
extern "C" Q_DECL_EXPORT
void ritual_set_16QShortcutPrivate12sc_whatsthis(
    QShortcutPrivate *self,
    const QString *value) {
  self->sc_whatsthis = *value;
}

//  reads the data member Qt::ShortcutContext QShortcutPrivate::sc_context
extern "C" Q_DECL_EXPORT
Qt::ShortcutContext ritual_get_16QShortcutPrivate10sc_context(
    QShortcutPrivate *self) {
  return self->sc_context;
}

//  writes the data member Qt::ShortcutContext QShortcutPrivate::sc_context
extern "C" Q_DECL_EXPORT
void ritual_set_16QShortcutPrivate10sc_context(
    QShortcutPrivate *self,
    Qt::ShortcutContext value) {
  self->sc_context = value;
}

//  reads the data member bool QShortcutPrivate::sc_enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_16QShortcutPrivate10sc_enabled(QShortcutPrivate *self) {
  return self->sc_enabled;
}

//  writes the data member bool QShortcutPrivate::sc_enabled
extern "C" Q_DECL_EXPORT
void ritual_set_16QShortcutPrivate10sc_enabled(
    QShortcutPrivate *self,
    bool value) {
  self->sc_enabled = value;
}

//  reads the data member bool QShortcutPrivate::sc_autorepeat
extern "C" Q_DECL_EXPORT
bool ritual_get_16QShortcutPrivate13sc_autorepeat(QShortcutPrivate *self) {
  return self->sc_autorepeat;
}

//  writes the data member bool QShortcutPrivate::sc_autorepeat
extern "C" Q_DECL_EXPORT
void ritual_set_16QShortcutPrivate13sc_autorepeat(
    QShortcutPrivate *self,
    bool value) {
  self->sc_autorepeat = value;
}

//  reads the data member QList<int> QShortcutPrivate::sc_ids
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_16QShortcutPrivate6sc_ids(QShortcutPrivate *self) {
  return &self->sc_ids;
}

//  writes the data member QList<int> QShortcutPrivate::sc_ids
extern "C" Q_DECL_EXPORT
void ritual_set_16QShortcutPrivate6sc_ids(
    QShortcutPrivate *self,
    const QList<int> *value) {
  self->sc_ids = *value;
}

#endif  // QT_CONFIG(shortcut)
