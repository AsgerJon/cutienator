//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qwidgetaction_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(action)
#include <QtWidgets/qwidgetaction.h>
#endif
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qwidgetaction_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QWidgetActionPrivate that Python can take functions over in. Every QWidgetActionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(action)
typedef void (*CuteQWidgetActionPrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(shortcut)
typedef void * (*CuteQWidgetActionPrivateCall1)(const void *, int *);
#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
typedef void * (*CuteQWidgetActionPrivateCall2)(const void *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
typedef void (*CuteQWidgetActionPrivateCall3)(const void *, QObject *, int *);
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWidgetActionPrivateCall4)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWidgetActionPrivate : public QWidgetActionPrivate {
public:
  using QWidgetActionPrivate::QWidgetActionPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN14QActionPrivate7destroyEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(shortcut)
    if (!std::strcmp(key, "_ZNK14QActionPrivate14contextMatcherEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZNK14QActionPrivate4menuEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(menu)
    if (!std::strcmp(key, "_ZN14QActionPrivate7setMenuEP7QObject")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(action)
  //  void QtWidgetsActionPrivate::destroy()
  void destroy() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWidgetActionPrivateCall0 cuteCall = reinterpret_cast<CuteQWidgetActionPrivateCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QtWidgetsActionPrivate::destroy();
  }
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
#if QT_CONFIG(shortcut)
  //  QShortcutMap::ContextMatcher QtWidgetsActionPrivate::contextMatcher()
  //      const
  QShortcutMap::ContextMatcher contextMatcher() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWidgetActionPrivateCall1 cuteCall = reinterpret_cast<CuteQWidgetActionPrivateCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QShortcutMap::ContextMatcher>(cuteGiven);
    }
    return QtWidgetsActionPrivate::contextMatcher();
  }
#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
#if QT_CONFIG(menu)
  //  QObject *QtWidgetsActionPrivate::menu() const
  QObject *menu() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWidgetActionPrivateCall2 cuteCall = reinterpret_cast<CuteQWidgetActionPrivateCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QtWidgetsActionPrivate::menu();
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
#if QT_CONFIG(menu)
  //  void QtWidgetsActionPrivate::setMenu(QObject *menu)
  void setMenu(QObject *menu) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWidgetActionPrivateCall3 cuteCall = reinterpret_cast<CuteQWidgetActionPrivateCall3>(taken[3]);
      cuteCall(this, menu, &cuteHandled);
      if (cuteHandled) return;
    }
    QtWidgetsActionPrivate::setMenu(menu);
  }
#endif  // QT_CONFIG(menu)
#endif  // QT_CONFIG(action)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWidgetActionPrivateCall4 cuteCall = reinterpret_cast<CuteQWidgetActionPrivateCall4>(taken[4]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWidgetAction *QWidgetActionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWidgetAction *ritual_ZN20QWidgetActionPrivate6q_funcEv(
    QWidgetActionPrivate *self) {
  return self->q_func();
}

//  const QWidgetAction *QWidgetActionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWidgetAction *ritual_ZNK20QWidgetActionPrivate6q_funcEv(
    const QWidgetActionPrivate *self) {
  return self->q_func();
}

//  QWidgetActionPrivate::QWidgetActionPrivate()
extern "C" Q_DECL_EXPORT
QWidgetActionPrivate *ritual_ZN20QWidgetActionPrivateC1Ev() {
  return new CuteQWidgetActionPrivate();
}

//  void QWidgetActionPrivate::widgetDestroyed(QObject *o)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QWidgetActionPrivate15widgetDestroyedEP7QObject(
    QWidgetActionPrivate *self,
    QObject *o) {
  self->widgetDestroyed(o);
}

//  a Python function taken by a CuteQWidgetActionPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWidgetActionPrivate(
    QWidgetActionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWidgetActionPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtWidgets/qwidget.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QWidget *>
//      QWidgetActionPrivate::createdWidgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_20QWidgetActionPrivate14createdWidgets(
    QWidgetActionPrivate *self) {
  return &self->createdWidgets;
}

//  writes the data member QList<QWidget *>
//      QWidgetActionPrivate::createdWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_20QWidgetActionPrivate14createdWidgets(
    QWidgetActionPrivate *self,
    const QList<QWidget *> *value) {
  self->createdWidgets = *value;
}

//  reads the data member uint QWidgetActionPrivate::defaultWidgetInUse
extern "C" Q_DECL_EXPORT
uint ritual_get_20QWidgetActionPrivate18defaultWidgetInUse(
    QWidgetActionPrivate *self) {
  return self->defaultWidgetInUse;
}

//  writes the data member uint QWidgetActionPrivate::defaultWidgetInUse
extern "C" Q_DECL_EXPORT
void ritual_set_20QWidgetActionPrivate18defaultWidgetInUse(
    QWidgetActionPrivate *self,
    uint value) {
  self->defaultWidgetInUse = value;
}

//  reads the data member uint QWidgetActionPrivate::autoCreated
extern "C" Q_DECL_EXPORT
uint ritual_get_20QWidgetActionPrivate11autoCreated(
    QWidgetActionPrivate *self) {
  return self->autoCreated;
}

//  writes the data member uint QWidgetActionPrivate::autoCreated
extern "C" Q_DECL_EXPORT
void ritual_set_20QWidgetActionPrivate11autoCreated(
    QWidgetActionPrivate *self,
    uint value) {
  self->autoCreated = value;
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(action)
#if QT_CONFIG(action)

//  reads the data member QPointer<QWidget>
//      QWidgetActionPrivate::defaultWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_20QWidgetActionPrivate13defaultWidget(
    QWidgetActionPrivate *self) {
  return (self->defaultWidget).data();
}

//  writes the data member QPointer<QWidget>
//      QWidgetActionPrivate::defaultWidget
extern "C" Q_DECL_EXPORT
void ritual_set_20QWidgetActionPrivate13defaultWidget(
    QWidgetActionPrivate *self,
    QWidget *value) {
  self->defaultWidget = QPointer<QWidget>(value);
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(action)
#if QT_CONFIG(action)

//  the QMetaType of QWidgetActionPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetActionPrivate() {
  return new QMetaType(QMetaType::fromType<QWidgetActionPrivate>());
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)
