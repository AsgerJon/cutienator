//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qaction_widgets_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(action)
#include <QtGui/qaction.h>
#endif
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qaction_widgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QtWidgetsActionPrivate that Python can take functions over in. Every QtWidgetsActionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(action)
typedef void (*CuteQtWidgetsActionPrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
typedef void * (*CuteQtWidgetsActionPrivateCall1)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
typedef void (*CuteQtWidgetsActionPrivateCall2)(const void *, QObject *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQtWidgetsActionPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQtWidgetsActionPrivate : public QtWidgetsActionPrivate {
public:
  using QtWidgetsActionPrivate::QtWidgetsActionPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN14QActionPrivate7destroyEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK14QActionPrivate4menuEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN14QActionPrivate7setMenuEP7QObject")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(action)
  //  void QtWidgetsActionPrivate::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQtWidgetsActionPrivateCall0 call = reinterpret_cast<CuteQtWidgetsActionPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QtWidgetsActionPrivate::destroy();
  }
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
#if QT_CONFIG(menu)
  //  QObject *QtWidgetsActionPrivate::menu() const
  QObject *menu() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQtWidgetsActionPrivateCall1 call = reinterpret_cast<CuteQtWidgetsActionPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QtWidgetsActionPrivate::menu();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
#if QT_CONFIG(menu)
  //  void QtWidgetsActionPrivate::setMenu(QObject *menu)
  void setMenu(QObject *menu) override {
    if (taken[2]) {
      int handled = 0;
      CuteQtWidgetsActionPrivateCall2 call = reinterpret_cast<CuteQtWidgetsActionPrivateCall2>(taken[2]);
      call(this, menu, &handled);
      if (handled) return;
    }
    QtWidgetsActionPrivate::setMenu(menu);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQtWidgetsActionPrivateCall3 call = reinterpret_cast<CuteQtWidgetsActionPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAction *QtWidgetsActionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN22QtWidgetsActionPrivate6q_funcEv(
    QtWidgetsActionPrivate *self) {
  return self->q_func();
}

//  const QAction *QtWidgetsActionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAction *ritual_ZNK22QtWidgetsActionPrivate6q_funcEv(
    const QtWidgetsActionPrivate *self) {
  return self->q_func();
}

//  QtWidgetsActionPrivate::QtWidgetsActionPrivate()
extern "C" Q_DECL_EXPORT
QtWidgetsActionPrivate *ritual_ZN22QtWidgetsActionPrivateC1Ev() {
  return new CuteQtWidgetsActionPrivate();
}

//  QtWidgetsActionPrivate::~QtWidgetsActionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtWidgetsActionPrivateD1Ev(QtWidgetsActionPrivate *self) {
  delete self;
}

//  void QtWidgetsActionPrivate::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtWidgetsActionPrivate7destroyEv(
    QtWidgetsActionPrivate *self) {
  self->destroy();
}

#if QT_CONFIG(shortcut)
//  QShortcutMap::ContextMatcher QtWidgetsActionPrivate::contextMatcher()
//      const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK22QtWidgetsActionPrivate14contextMatcherEv(
    const QtWidgetsActionPrivate *self) {
  return reinterpret_cast<void *>(self->contextMatcher());
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(menu)
//  QObject *QtWidgetsActionPrivate::menu() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK22QtWidgetsActionPrivate4menuEv(
    const QtWidgetsActionPrivate *self) {
  return self->menu();
}
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
//  void QtWidgetsActionPrivate::setMenu(QObject *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtWidgetsActionPrivate7setMenuEP7QObject(
    QtWidgetsActionPrivate *self,
    QObject *menu) {
  self->setMenu(menu);
}
#endif  // QT_CONFIG(menu)

//  a Python function taken by a CuteQtWidgetsActionPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtWidgetsActionPrivate(
    QtWidgetsActionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtWidgetsActionPrivate *>(self)->take(key, call);
}

//  void QtWidgetsActionPrivate::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QtWidgetsActionPrivate7destroyEv(
    QtWidgetsActionPrivate *self) {
  self->QtWidgetsActionPrivate::destroy();
}

#if QT_CONFIG(menu)
//  QObject *QtWidgetsActionPrivate::menu() const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK22QtWidgetsActionPrivate4menuEv(
    const QtWidgetsActionPrivate *self) {
  return self->QtWidgetsActionPrivate::menu();
}
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
//  void QtWidgetsActionPrivate::setMenu(QObject *menu)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QtWidgetsActionPrivate7setMenuEP7QObject(
    QtWidgetsActionPrivate *self,
    QObject *menu) {
  self->QtWidgetsActionPrivate::setMenu(menu);
}
#endif  // QT_CONFIG(menu)

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(action)
#if QT_CONFIG(action)

#if QT_CONFIG(menu)
//  reads the data member QPointer<QMenu> QtWidgetsActionPrivate::m_menu
extern "C" Q_DECL_EXPORT
QMenu *ritual_get_22QtWidgetsActionPrivate6m_menu(
    QtWidgetsActionPrivate *self) {
  return (self->m_menu).data();
}
#endif  // QT_CONFIG(menu)

#if QT_CONFIG(menu)
//  writes the data member QPointer<QMenu> QtWidgetsActionPrivate::m_menu
extern "C" Q_DECL_EXPORT
void ritual_set_22QtWidgetsActionPrivate6m_menu(
    QtWidgetsActionPrivate *self,
    QMenu *value) {
  self->m_menu = QPointer<QMenu>(value);
}
#endif  // QT_CONFIG(menu)

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)
