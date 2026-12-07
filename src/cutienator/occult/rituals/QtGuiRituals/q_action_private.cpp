//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qaction_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qaction.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qaction_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QActionPrivate that Python can take functions over in. Every QActionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(action)
typedef void (*CuteQActionPrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
#if QT_CONFIG(shortcut)
typedef void * (*CuteQActionPrivateCall1)(const void *, int *);
#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
typedef void * (*CuteQActionPrivateCall2)(const void *, int *);
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
typedef void (*CuteQActionPrivateCall3)(const void *, QObject *, int *);
#endif  // QT_CONFIG(action)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQActionPrivateCall4)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQActionPrivate : public QActionPrivate {
public:
  using QActionPrivate::QActionPrivate;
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
    if (!std::strcmp(key, "_ZNK14QActionPrivate4menuEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN14QActionPrivate7setMenuEP7QObject")) {
      taken[3] = call;
      return true;
    }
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
  //  void QActionPrivate::destroy()
  void destroy() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQActionPrivateCall0 cuteCall = reinterpret_cast<CuteQActionPrivateCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QActionPrivate::destroy();
  }
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
#if QT_CONFIG(shortcut)
  //  QShortcutMap::ContextMatcher QActionPrivate::contextMatcher() const
  QShortcutMap::ContextMatcher contextMatcher() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQActionPrivateCall1 cuteCall = reinterpret_cast<CuteQActionPrivateCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return reinterpret_cast<QShortcutMap::ContextMatcher>(cuteGiven);
    }
    return QActionPrivate::contextMatcher();
  }
#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
  //  QObject *QActionPrivate::menu() const
  QObject *menu() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQActionPrivateCall2 cuteCall = reinterpret_cast<CuteQActionPrivateCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QObject *>(cuteGiven);
    }
    return QActionPrivate::menu();
  }
#endif  // QT_CONFIG(action)

#if QT_CONFIG(action)
  //  void QActionPrivate::setMenu(QObject *menu)
  void setMenu(QObject *menu) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQActionPrivateCall3 cuteCall = reinterpret_cast<CuteQActionPrivateCall3>(taken[3]);
      cuteCall(this, menu, &cuteHandled);
      if (cuteHandled) return;
    }
    QActionPrivate::setMenu(menu);
  }
#endif  // QT_CONFIG(action)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQActionPrivateCall4 cuteCall = reinterpret_cast<CuteQActionPrivateCall4>(taken[4]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAction *QActionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN14QActionPrivate6q_funcEv(QActionPrivate *self) {
  return self->q_func();
}

//  const QAction *QActionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAction *ritual_ZNK14QActionPrivate6q_funcEv(
    const QActionPrivate *self) {
  return self->q_func();
}

//  QActionPrivate::QActionPrivate()
extern "C" Q_DECL_EXPORT
QActionPrivate *ritual_ZN14QActionPrivateC1Ev() {
  return new CuteQActionPrivate();
}

//  QActionPrivate::~QActionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QActionPrivateD1Ev(QActionPrivate *self) {
  delete self;
}

//  void QActionPrivate::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QActionPrivate7destroyEv(QActionPrivate *self) {
  self->destroy();
}

#if QT_CONFIG(shortcut)
//  QShortcutMap::ContextMatcher QActionPrivate::contextMatcher() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK14QActionPrivate14contextMatcherEv(
    const QActionPrivate *self) {
  return reinterpret_cast<void *>(self->contextMatcher());
}
#endif  // QT_CONFIG(shortcut)

//  QActionPrivate *QActionPrivate::get(QAction *q)
extern "C" Q_DECL_EXPORT
QActionPrivate *ritual_ZN14QActionPrivate3getEP7QAction(QAction *q) {
  return QActionPrivate::get(q);
}

//  bool QActionPrivate::setEnabled(bool enable, bool byGroup)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QActionPrivate10setEnabledEbb(
    QActionPrivate *self,
    bool enable,
    bool byGroup) {
  return self->setEnabled(enable, byGroup);
}

//  void QActionPrivate::setVisible(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QActionPrivate10setVisibleEb(QActionPrivate *self, bool b) {
  self->setVisible(b);
}

//  QObject *QActionPrivate::menu() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK14QActionPrivate4menuEv(const QActionPrivate *self) {
  return self->menu();
}

//  void QActionPrivate::setMenu(QObject *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QActionPrivate7setMenuEP7QObject(
    QActionPrivate *self,
    QObject *menu) {
  self->setMenu(menu);
}

#if QT_CONFIG(shortcut)
//  void QActionPrivate::redoGrab(QShortcutMap &map)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QActionPrivate8redoGrabER12QShortcutMap(
    QActionPrivate *self,
    QShortcutMap *map) {
  self->redoGrab(*map);
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
//  void QActionPrivate::setShortcutEnabled(bool enable, QShortcutMap &map)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QActionPrivate18setShortcutEnabledEbR12QShortcutMap(
    QActionPrivate *self,
    bool enable,
    QShortcutMap *map) {
  self->setShortcutEnabled(enable, *map);
}
#endif  // QT_CONFIG(shortcut)

//  bool QActionPrivate::showStatusText(QObject *widget, const QString &str)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QActionPrivate14showStatusTextEP7QObjectRK7QString(
    QActionPrivate *self,
    QObject *widget,
    const QString *str) {
  return self->showStatusText(widget, *str);
}

//  void QActionPrivate::sendDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QActionPrivate15sendDataChangedEv(QActionPrivate *self) {
  self->sendDataChanged();
}

//  a Python function taken by a CuteQActionPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QActionPrivate(
    QActionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQActionPrivate *>(self)->take(key, call);
}

//  void QActionPrivate::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QActionPrivate7destroyEv(QActionPrivate *self) {
  self->QActionPrivate::destroy();
}

//  QObject *QActionPrivate::menu() const
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZNK14QActionPrivate4menuEv(const QActionPrivate *self) {
  return self->QActionPrivate::menu();
}

//  void QActionPrivate::setMenu(QObject *menu)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QActionPrivate7setMenuEP7QObject(
    QActionPrivate *self,
    QObject *menu) {
  self->QActionPrivate::setMenu(menu);
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(action)
#if QT_CONFIG(action)
#include <QtGui/qicon.h>
#include <QtGui/qkeysequence.h>
#include <QtCore/qvariant.h>
#include <QtCore/qobject.h>
#include <QtGui/qfont.h>
#include <QtCore/qlist.h>

//  reads the data member QString QActionPrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QActionPrivate4text(QActionPrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QActionPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate4text(
    QActionPrivate *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QString QActionPrivate::iconText
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QActionPrivate8iconText(QActionPrivate *self) {
  return new QString(self->iconText);
}

//  writes the data member QString QActionPrivate::iconText
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate8iconText(
    QActionPrivate *self,
    const QString *value) {
  self->iconText = *value;
}

//  reads the data member QIcon QActionPrivate::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_14QActionPrivate4icon(QActionPrivate *self) {
  return &self->icon;
}

//  writes the data member QIcon QActionPrivate::icon
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate4icon(
    QActionPrivate *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member QString QActionPrivate::tooltip
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QActionPrivate7tooltip(QActionPrivate *self) {
  return new QString(self->tooltip);
}

//  writes the data member QString QActionPrivate::tooltip
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate7tooltip(
    QActionPrivate *self,
    const QString *value) {
  self->tooltip = *value;
}

//  reads the data member QString QActionPrivate::statustip
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QActionPrivate9statustip(QActionPrivate *self) {
  return new QString(self->statustip);
}

//  writes the data member QString QActionPrivate::statustip
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate9statustip(
    QActionPrivate *self,
    const QString *value) {
  self->statustip = *value;
}

//  reads the data member QString QActionPrivate::whatsthis
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QActionPrivate9whatsthis(QActionPrivate *self) {
  return new QString(self->whatsthis);
}

//  writes the data member QString QActionPrivate::whatsthis
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate9whatsthis(
    QActionPrivate *self,
    const QString *value) {
  self->whatsthis = *value;
}

#if QT_CONFIG(shortcut)
//  reads the data member QList<QKeySequence> QActionPrivate::shortcuts
extern "C" Q_DECL_EXPORT
QList<QKeySequence> *ritual_get_14QActionPrivate9shortcuts(
    QActionPrivate *self) {
  return &self->shortcuts;
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
//  writes the data member QList<QKeySequence> QActionPrivate::shortcuts
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate9shortcuts(
    QActionPrivate *self,
    const QList<QKeySequence> *value) {
  self->shortcuts = *value;
}
#endif  // QT_CONFIG(shortcut)

//  reads the data member QVariant QActionPrivate::userData
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_14QActionPrivate8userData(QActionPrivate *self) {
  return &self->userData;
}

//  writes the data member QVariant QActionPrivate::userData
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate8userData(
    QActionPrivate *self,
    const QVariant *value) {
  self->userData = *value;
}

//  reads the data member QObjectList QActionPrivate::associatedObjects
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_14QActionPrivate17associatedObjects(
    QActionPrivate *self) {
  return &self->associatedObjects;
}

//  writes the data member QObjectList QActionPrivate::associatedObjects
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate17associatedObjects(
    QActionPrivate *self,
    const QList<QObject *> *value) {
  self->associatedObjects = *value;
}

#if QT_CONFIG(shortcut)
//  reads the data member QList<int> QActionPrivate::shortcutIds
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_14QActionPrivate11shortcutIds(QActionPrivate *self) {
  return &self->shortcutIds;
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
//  writes the data member QList<int> QActionPrivate::shortcutIds
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate11shortcutIds(
    QActionPrivate *self,
    const QList<int> *value) {
  self->shortcutIds = *value;
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
//  reads the data member Qt::ShortcutContext QActionPrivate::shortcutContext
extern "C" Q_DECL_EXPORT
Qt::ShortcutContext ritual_get_14QActionPrivate15shortcutContext(
    QActionPrivate *self) {
  return self->shortcutContext;
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
//  writes the data member Qt::ShortcutContext
//      QActionPrivate::shortcutContext
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate15shortcutContext(
    QActionPrivate *self,
    Qt::ShortcutContext value) {
  self->shortcutContext = value;
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
//  reads the data member uint QActionPrivate::autorepeat
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate10autorepeat(QActionPrivate *self) {
  return self->autorepeat;
}
#endif  // QT_CONFIG(shortcut)

#if QT_CONFIG(shortcut)
//  writes the data member uint QActionPrivate::autorepeat
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate10autorepeat(
    QActionPrivate *self,
    uint value) {
  self->autorepeat = value;
}
#endif  // QT_CONFIG(shortcut)

//  reads the data member QFont QActionPrivate::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_14QActionPrivate4font(QActionPrivate *self) {
  return &self->font;
}

//  writes the data member QFont QActionPrivate::font
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate4font(
    QActionPrivate *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member uint QActionPrivate::enabled
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate7enabled(QActionPrivate *self) {
  return self->enabled;
}

//  writes the data member uint QActionPrivate::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate7enabled(QActionPrivate *self, uint value) {
  self->enabled = value;
}

//  reads the data member uint QActionPrivate::explicitEnabled
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate15explicitEnabled(QActionPrivate *self) {
  return self->explicitEnabled;
}

//  writes the data member uint QActionPrivate::explicitEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate15explicitEnabled(
    QActionPrivate *self,
    uint value) {
  self->explicitEnabled = value;
}

//  reads the data member uint QActionPrivate::explicitEnabledValue
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate20explicitEnabledValue(
    QActionPrivate *self) {
  return self->explicitEnabledValue;
}

//  writes the data member uint QActionPrivate::explicitEnabledValue
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate20explicitEnabledValue(
    QActionPrivate *self,
    uint value) {
  self->explicitEnabledValue = value;
}

//  reads the data member uint QActionPrivate::visible
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate7visible(QActionPrivate *self) {
  return self->visible;
}

//  writes the data member uint QActionPrivate::visible
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate7visible(QActionPrivate *self, uint value) {
  self->visible = value;
}

//  reads the data member uint QActionPrivate::forceInvisible
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate14forceInvisible(QActionPrivate *self) {
  return self->forceInvisible;
}

//  writes the data member uint QActionPrivate::forceInvisible
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate14forceInvisible(
    QActionPrivate *self,
    uint value) {
  self->forceInvisible = value;
}

//  reads the data member uint QActionPrivate::checkable
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate9checkable(QActionPrivate *self) {
  return self->checkable;
}

//  writes the data member uint QActionPrivate::checkable
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate9checkable(
    QActionPrivate *self,
    uint value) {
  self->checkable = value;
}

//  reads the data member uint QActionPrivate::checked
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate7checked(QActionPrivate *self) {
  return self->checked;
}

//  writes the data member uint QActionPrivate::checked
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate7checked(QActionPrivate *self, uint value) {
  self->checked = value;
}

//  reads the data member uint QActionPrivate::separator
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate9separator(QActionPrivate *self) {
  return self->separator;
}

//  writes the data member uint QActionPrivate::separator
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate9separator(
    QActionPrivate *self,
    uint value) {
  self->separator = value;
}

//  reads the data member uint QActionPrivate::fontSet
extern "C" Q_DECL_EXPORT
uint ritual_get_14QActionPrivate7fontSet(QActionPrivate *self) {
  return self->fontSet;
}

//  writes the data member uint QActionPrivate::fontSet
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate7fontSet(QActionPrivate *self, uint value) {
  self->fontSet = value;
}

//  reads the data member int QActionPrivate::iconVisibleInMenu
extern "C" Q_DECL_EXPORT
int ritual_get_14QActionPrivate17iconVisibleInMenu(QActionPrivate *self) {
  return self->iconVisibleInMenu;
}

//  writes the data member int QActionPrivate::iconVisibleInMenu
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate17iconVisibleInMenu(
    QActionPrivate *self,
    int value) {
  self->iconVisibleInMenu = value;
}

//  reads the data member int QActionPrivate::shortcutVisibleInContextMenu
extern "C" Q_DECL_EXPORT
int ritual_get_14QActionPrivate28shortcutVisibleInContextMenu(
    QActionPrivate *self) {
  return self->shortcutVisibleInContextMenu;
}

//  writes the data member int QActionPrivate::shortcutVisibleInContextMenu
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate28shortcutVisibleInContextMenu(
    QActionPrivate *self,
    int value) {
  self->shortcutVisibleInContextMenu = value;
}

//  reads the data member QAction::MenuRole QActionPrivate::menuRole
extern "C" Q_DECL_EXPORT
QAction::MenuRole ritual_get_14QActionPrivate8menuRole(
    QActionPrivate *self) {
  return self->menuRole;
}

//  writes the data member QAction::MenuRole QActionPrivate::menuRole
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate8menuRole(
    QActionPrivate *self,
    QAction::MenuRole value) {
  self->menuRole = value;
}

//  reads the data member QAction::Priority QActionPrivate::priority
extern "C" Q_DECL_EXPORT
QAction::Priority ritual_get_14QActionPrivate8priority(
    QActionPrivate *self) {
  return self->priority;
}

//  writes the data member QAction::Priority QActionPrivate::priority
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate8priority(
    QActionPrivate *self,
    QAction::Priority value) {
  self->priority = value;
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(action)
#if QT_CONFIG(action)

//  reads the data member QPointer<QActionGroup> QActionPrivate::group
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_get_14QActionPrivate5group(QActionPrivate *self) {
  return (self->group).data();
}

//  writes the data member QPointer<QActionGroup> QActionPrivate::group
extern "C" Q_DECL_EXPORT
void ritual_set_14QActionPrivate5group(
    QActionPrivate *self,
    QActionGroup *value) {
  self->group = QPointer<QActionGroup>(value);
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(action)
#if QT_CONFIG(action)

#if QT_CONFIG(shortcut)
//  QShortcutMap::ContextMatcher QActionPrivate::contextMatcher() const
extern "C" Q_DECL_EXPORT
void *ritual_own_ZNK14QActionPrivate14contextMatcherEv(
    const QActionPrivate *self) {
  return reinterpret_cast<void *>(self->QActionPrivate::contextMatcher());
}
#endif  // QT_CONFIG(shortcut)

//  the QMetaType of QActionPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QActionPrivate() {
  return new QMetaType(QMetaType::fromType<QActionPrivate>());
}

#endif  // QT_CONFIG(action)
#endif  // QT_CONFIG(action)
