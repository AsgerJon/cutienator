//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquicknativemenuitem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquicknativemenuitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickicon_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickNativeMenuItem that Python can take functions over in. Every QQuickNativeMenuItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickNativeMenuItemCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickNativeMenuItemCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickNativeMenuItemCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickNativeMenuItemCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickNativeMenuItemCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickNativeMenuItemCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickNativeMenuItemCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickNativeMenuItem : public QQuickNativeMenuItem {
public:
  using QQuickNativeMenuItem::QQuickNativeMenuItem;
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
      int handled = 0;
      CuteQQuickNativeMenuItemCall0 call = reinterpret_cast<CuteQQuickNativeMenuItemCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickNativeMenuItemCall1 call = reinterpret_cast<CuteQQuickNativeMenuItemCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickNativeMenuItemCall2 call = reinterpret_cast<CuteQQuickNativeMenuItemCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickNativeMenuItemCall3 call = reinterpret_cast<CuteQQuickNativeMenuItemCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickNativeMenuItemCall4 call = reinterpret_cast<CuteQQuickNativeMenuItemCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickNativeMenuItemCall5 call = reinterpret_cast<CuteQQuickNativeMenuItemCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickNativeMenuItemCall6 call = reinterpret_cast<CuteQQuickNativeMenuItemCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QQuickNativeMenuItem::metaObject();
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
    return QQuickNativeMenuItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickNativeMenuItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickNativeMenuItem10metaObjectEv(
    const QQuickNativeMenuItem *self) {
  return self->metaObject();
}

//  void *QQuickNativeMenuItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickNativeMenuItem11qt_metacastEPKc(
    QQuickNativeMenuItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickNativeMenuItem::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickNativeMenuItem11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickNativeMenuItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickNativeMenuItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQuickNativeMenuItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickNativeMenuItem::tr(s, c, n));
}

//  QQuickNativeMenuItem
//      *QQuickNativeMenuItem::createFromNonNativeItem(QQuickMenu
//      *parentMenu, QQuickItem *nonNativeItem)
extern "C" Q_DECL_EXPORT
QQuickNativeMenuItem *ritual_ZN20QQuickNativeMenuItem23createFromNonNativeItemEP10QQuickMenuP10QQuickItem(
    QQuickMenu *parentMenu,
    QQuickItem *nonNativeItem) {
  return QQuickNativeMenuItem::createFromNonNativeItem(
      parentMenu,
      nonNativeItem);
}

//  QQuickNativeMenuItem::~QQuickNativeMenuItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNativeMenuItemD1Ev(QQuickNativeMenuItem *self) {
  delete self;
}

//  QQuickAction *QQuickNativeMenuItem::action() const
extern "C" Q_DECL_EXPORT
QQuickAction *ritual_ZNK20QQuickNativeMenuItem6actionEv(
    const QQuickNativeMenuItem *self) {
  return self->action();
}

//  QQuickMenu *QQuickNativeMenuItem::subMenu() const
extern "C" Q_DECL_EXPORT
QQuickMenu *ritual_ZNK20QQuickNativeMenuItem7subMenuEv(
    const QQuickNativeMenuItem *self) {
  return self->subMenu();
}

//  QQuickMenuSeparator *QQuickNativeMenuItem::separator() const
extern "C" Q_DECL_EXPORT
QQuickMenuSeparator *ritual_ZNK20QQuickNativeMenuItem9separatorEv(
    const QQuickNativeMenuItem *self) {
  return self->separator();
}

//  QPlatformMenuItem *QQuickNativeMenuItem::handle() const
extern "C" Q_DECL_EXPORT
QPlatformMenuItem *ritual_ZNK20QQuickNativeMenuItem6handleEv(
    const QQuickNativeMenuItem *self) {
  return self->handle();
}

//  void QQuickNativeMenuItem::sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNativeMenuItem4syncEv(QQuickNativeMenuItem *self) {
  self->sync();
}

//  QQuickIcon QQuickNativeMenuItem::effectiveIcon() const
extern "C" Q_DECL_EXPORT
QQuickIcon *ritual_ZNK20QQuickNativeMenuItem13effectiveIconEv(
    const QQuickNativeMenuItem *self) {
  return new QQuickIcon(self->effectiveIcon());
}

//  QQuickNativeIconLoader *QQuickNativeMenuItem::iconLoader() const
extern "C" Q_DECL_EXPORT
QQuickNativeIconLoader *ritual_ZNK20QQuickNativeMenuItem10iconLoaderEv(
    const QQuickNativeMenuItem *self) {
  return self->iconLoader();
}

//  void QQuickNativeMenuItem::reloadIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNativeMenuItem10reloadIconEv(
    QQuickNativeMenuItem *self) {
  self->reloadIcon();
}

//  QString QQuickNativeMenuItem::debugText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQuickNativeMenuItem9debugTextEv(
    const QQuickNativeMenuItem *self) {
  return new QString(self->debugText());
}

//  void QQuickNativeMenuItem::updateIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNativeMenuItem10updateIconEv(
    QQuickNativeMenuItem *self) {
  self->updateIcon();
}

//  QQuickNativeMenuItem::QQuickNativeMenuItem(QQuickMenu *parentMenu,
//      QQuickItem *nonNativeItem, Type type)
extern "C" Q_DECL_EXPORT
QQuickNativeMenuItem *ritual_ZN20QQuickNativeMenuItemC1EP10QQuickMenuP10QQuickItemNS_4TypeE(
    QQuickMenu *parentMenu,
    QQuickItem *nonNativeItem,
    QQuickNativeMenuItem::Type type) {
  return new CuteQQuickNativeMenuItem(parentMenu, nonNativeItem, type);
}

//  void QQuickNativeMenuItem::addShortcut()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNativeMenuItem11addShortcutEv(
    QQuickNativeMenuItem *self) {
  self->addShortcut();
}

//  void QQuickNativeMenuItem::removeShortcut()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNativeMenuItem14removeShortcutEv(
    QQuickNativeMenuItem *self) {
  self->removeShortcut();
}

//  a Python function taken by a CuteQQuickNativeMenuItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickNativeMenuItem(
    QQuickNativeMenuItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickNativeMenuItem *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickNativeMenuItem, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickNativeMenuItem() {
  return &QQuickNativeMenuItem::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QQuickMenu * QQuickNativeMenuItem::m_parentMenu
extern "C" Q_DECL_EXPORT
QQuickMenu *ritual_get_20QQuickNativeMenuItem12m_parentMenu(
    QQuickNativeMenuItem *self) {
  return self->m_parentMenu;
}

//  writes the data member QQuickMenu * QQuickNativeMenuItem::m_parentMenu
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickNativeMenuItem12m_parentMenu(
    QQuickNativeMenuItem *self,
    QQuickMenu *value) {
  self->m_parentMenu = value;
}

//  reads the data member QQuickItem * QQuickNativeMenuItem::m_nonNativeItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_20QQuickNativeMenuItem15m_nonNativeItem(
    QQuickNativeMenuItem *self) {
  return self->m_nonNativeItem;
}

//  writes the data member QQuickItem * QQuickNativeMenuItem::m_nonNativeItem
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickNativeMenuItem15m_nonNativeItem(
    QQuickNativeMenuItem *self,
    QQuickItem *value) {
  self->m_nonNativeItem = value;
}

//  reads the data member Type QQuickNativeMenuItem::m_type
extern "C" Q_DECL_EXPORT
QQuickNativeMenuItem::Type ritual_get_20QQuickNativeMenuItem6m_type(
    QQuickNativeMenuItem *self) {
  return self->m_type;
}

//  writes the data member Type QQuickNativeMenuItem::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickNativeMenuItem6m_type(
    QQuickNativeMenuItem *self,
    QQuickNativeMenuItem::Type value) {
  self->m_type = value;
}

//  reads the data member QQuickNativeIconLoader *
//      QQuickNativeMenuItem::m_iconLoader
extern "C" Q_DECL_EXPORT
QQuickNativeIconLoader *ritual_get_20QQuickNativeMenuItem12m_iconLoader(
    QQuickNativeMenuItem *self) {
  return self->m_iconLoader;
}

//  writes the data member QQuickNativeIconLoader *
//      QQuickNativeMenuItem::m_iconLoader
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickNativeMenuItem12m_iconLoader(
    QQuickNativeMenuItem *self,
    QQuickNativeIconLoader *value) {
  self->m_iconLoader = value;
}

//  reads the data member int QQuickNativeMenuItem::m_shortcutId
extern "C" Q_DECL_EXPORT
int ritual_get_20QQuickNativeMenuItem12m_shortcutId(
    QQuickNativeMenuItem *self) {
  return self->m_shortcutId;
}

//  writes the data member int QQuickNativeMenuItem::m_shortcutId
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickNativeMenuItem12m_shortcutId(
    QQuickNativeMenuItem *self,
    int value) {
  self->m_shortcutId = value;
}

//  reads the data member bool QQuickNativeMenuItem::m_syncing
extern "C" Q_DECL_EXPORT
bool ritual_get_20QQuickNativeMenuItem9m_syncing(
    QQuickNativeMenuItem *self) {
  return self->m_syncing;
}

//  writes the data member bool QQuickNativeMenuItem::m_syncing
extern "C" Q_DECL_EXPORT
void ritual_set_20QQuickNativeMenuItem9m_syncing(
    QQuickNativeMenuItem *self,
    bool value) {
  self->m_syncing = value;
}

//  QList<QQuickNativeMenuItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickNativeMenuItem *> *ritual_list_make_QQuickNativeMenuItem_ptr() {
  return new QList<QQuickNativeMenuItem *>();
}

//  void QList<QQuickNativeMenuItem *>::append(const QQuickNativeMenuItem *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickNativeMenuItem_ptr(
    QList<QQuickNativeMenuItem *> *self,
    QQuickNativeMenuItem *element) {
  self->append(element);
}

//  qsizetype QList<QQuickNativeMenuItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickNativeMenuItem_ptr(
    const QList<QQuickNativeMenuItem *> *self) {
  return self->size();
}

//  const QQuickNativeMenuItem * &QList<QQuickNativeMenuItem *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQuickNativeMenuItem *ritual_list_at_QQuickNativeMenuItem_ptr(
    const QList<QQuickNativeMenuItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickNativeMenuItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickNativeMenuItem_ptr(
    QList<QQuickNativeMenuItem *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuickNativeMenuItem *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickNativeMenuItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickNativeMenuItem *>>());
}

//  the QMetaSequence of QList<QQuickNativeMenuItem *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickNativeMenuItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickNativeMenuItem *>>());
}
