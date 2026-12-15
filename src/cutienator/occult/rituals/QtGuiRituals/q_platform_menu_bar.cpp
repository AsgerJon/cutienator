//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformMenuBar: the menu bar Qt's platform has behind a QMenuBar, as
//  macOS has one at the top of its screen. Qt declares it in
//  'qpa/qplatformmenu.h'. The dev tooling writes no ritual file for a class
//  of that folder.
#include <QtGui/qpa/qplatformmenu.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qicon.h>
#include <QtGui/qkeysequence.h>
#include <QtGui/qwindow.h>
#include <cstring>

//  Whether Qt has a platform, whose theme makes the menus of the system. Qt
//  asks the theme without looking whether there is one.
static bool cuteHasTheme() {
  return qobject_cast<QGuiApplication *>(QCoreApplication::instance());
}

//  A QPlatformMenuBar that Python can take functions over in. Every one
//  Python makes is of this class. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. An abstract
//  method has none of Qt's, and does nothing without one.
class CuteQPlatformMenuBar : public QPlatformMenuBar {
public:
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    static const char *const keys[] = {
        "_ZN16QPlatformMenuBar10insertMenuEP13QPlatformMenuS1_",
        "_ZN16QPlatformMenuBar10removeMenuEP13QPlatformMenu",
        "_ZN16QPlatformMenuBar8syncMenuEP13QPlatformMenu",
        "_ZN16QPlatformMenuBar14handleReparentEP7QWindow",
        "_ZNK16QPlatformMenuBar12parentWindowEv",
        "_ZNK16QPlatformMenuBar10menuForTagEy",
        "_ZNK16QPlatformMenuBar10createMenuEv",
        "_ZN7QObject5eventEP6QEvent",
        "_ZN7QObject11eventFilterEPS_P6QEvent",
        "_ZN7QObject10timerEventEP11QTimerEvent",
        "_ZN7QObject10childEventEP11QChildEvent",
        "_ZN7QObject11customEventEP6QEvent",
        "_ZN7QObject13connectNotifyERK11QMetaMethod",
        "_ZN7QObject16disconnectNotifyERK11QMetaMethod",
    };
    for (int place = 0; place < 14; ++place) {
      if (std::strcmp(key, keys[place])) continue;
      taken[place] = call;
      return true;
    }
    return false;
  }

  //  void QPlatformMenuBar::insertMenu(QPlatformMenu *menu, QPlatformMenu
  //      *before)
  void insertMenu(QPlatformMenu *menu, QPlatformMenu *before) override {
    if (taken[0]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QPlatformMenu *,
          QPlatformMenu *,
          int *)>(taken[0]);
      call(this, menu, before, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuBar::removeMenu(QPlatformMenu *menu)
  void removeMenu(QPlatformMenu *menu) override {
    if (taken[1]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QPlatformMenu *,
          int *)>(taken[1]);
      call(this, menu, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuBar::syncMenu(QPlatformMenu *menuItem)
  void syncMenu(QPlatformMenu *menuItem) override {
    if (taken[2]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QPlatformMenu *,
          int *)>(taken[2]);
      call(this, menuItem, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuBar::handleReparent(QWindow *newParentWindow)
  void handleReparent(QWindow *newParentWindow) override {
    if (taken[3]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QWindow *,
          int *)>(taken[3]);
      call(this, newParentWindow, &handled);
      if (handled) return;
    }
  }

  //  QWindow *QPlatformMenuBar::parentWindow() const
  QWindow *parentWindow() const override {
    if (taken[4]) {
      int handled = 0;
      const auto call = reinterpret_cast<QWindow *(*)(
          const void *,
          int *)>(taken[4]);
      const auto given = call(this, &handled);
      if (handled) return given;
    }
    return QPlatformMenuBar::parentWindow();
  }

  //  QPlatformMenu *QPlatformMenuBar::menuForTag(quintptr tag) const
  QPlatformMenu *menuForTag(quintptr tag) const override {
    if (taken[5]) {
      int handled = 0;
      const auto call = reinterpret_cast<QPlatformMenu *(*)(
          const void *,
          unsigned long long,
          int *)>(taken[5]);
      const auto given = call(this, tag, &handled);
      if (handled) return given;
    }
    return nullptr;
  }

  //  QPlatformMenu *QPlatformMenuBar::createMenu() const
  QPlatformMenu *createMenu() const override {
    if (taken[6]) {
      int handled = 0;
      const auto call = reinterpret_cast<QPlatformMenu *(*)(
          const void *, int *)>(taken[6]);
      QPlatformMenu *given = call(this, &handled);
      return handled ? given : nullptr;
    }
    return cuteHasTheme() ? QPlatformMenuBar::createMenu() : nullptr;
  }

  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QEvent *, int *)>(taken[7]);
      const bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }

  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QObject *, QEvent *, int *)>(taken[8]);
      const bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }

  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QTimerEvent *, int *)>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }

  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QChildEvent *, int *)>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }

  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QEvent *, int *)>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }

  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }

  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[13]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }

  //  The extra method list of the class of Python this object is of: one for
  //  each class, made by ritual_cute_class_meta and handed over by
  //  ritual_cute_set_class_meta, with the function running its methods
  //  (cuteMetaInvoke of cute_slot_object). Qt asks 'metaObject()' for the
  //  list, as of every class moc wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QPlatformMenuBar::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute' in ASCII)
  //  and its function, and hands that function each call of a method of the
  //  list by its number, with the list the method is in and its place there;
  //  every other call goes to Qt. A list Python made has no
  //  'static_metacall', where every one moc wrote has one.
  int qt_metacall(QMetaObject::Call kind, int index,
                  void **arguments) override {
    if (kind == QMetaObject::CustomCall && index == -0x43757465) {
      cuteClassMeta = static_cast<const QMetaObject *>(arguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(arguments[1]);
      return 1;
    }
    if (kind == QMetaObject::InvokeMetaMethod && cuteClassMeta
        && cuteMetaInvoke) {
      const QMetaObject *owner = cuteClassMeta;
      while (owner && index < owner->methodOffset())
        owner = owner->superClass();
      if (owner && !owner->d.static_metacall)
        return cuteMetaInvoke(
            this, owner, index - owner->methodOffset(), arguments);
    }
    return QPlatformMenuBar::qt_metacall(kind, index, arguments);
  }
};

//  const QMetaObject *QPlatformMenuBar::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_platform_menu_bar_meta_object(
    const QPlatformMenuBar *self) {
  return self->metaObject();
}

//  static QString QPlatformMenuBar::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_menu_bar_tr(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformMenuBar::tr(s, c, n));
}

//  QPlatformMenuBar::QPlatformMenuBar()
extern "C" Q_DECL_EXPORT
QPlatformMenuBar *ritual_cute_platform_menu_bar_new() {
  return new CuteQPlatformMenuBar;
}

//  void QPlatformMenuBar::insertMenu(QPlatformMenu *menu, QPlatformMenu
//      *before)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_bar_insert_menu(
    QPlatformMenuBar *self,
    QPlatformMenu *menu,
    QPlatformMenu *before) {
  self->insertMenu(menu, before);
}

//  void QPlatformMenuBar::removeMenu(QPlatformMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_bar_remove_menu(
    QPlatformMenuBar *self,
    QPlatformMenu *menu) {
  self->removeMenu(menu);
}

//  void QPlatformMenuBar::syncMenu(QPlatformMenu *menuItem)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_bar_sync_menu(
    QPlatformMenuBar *self,
    QPlatformMenu *menuItem) {
  self->syncMenu(menuItem);
}

//  void QPlatformMenuBar::handleReparent(QWindow *newParentWindow)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_bar_handle_reparent(
    QPlatformMenuBar *self,
    QWindow *newParentWindow) {
  self->handleReparent(newParentWindow);
}

//  QWindow *QPlatformMenuBar::parentWindow() const: Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
QWindow *ritual_cute_platform_menu_bar_parent_window(
    const QPlatformMenuBar *self) {
  if (dynamic_cast<const CuteQPlatformMenuBar *>(self))
    return self->QPlatformMenuBar::parentWindow();
  return self->parentWindow();
}

//  QPlatformMenu *QPlatformMenuBar::menuForTag(quintptr tag) const
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_cute_platform_menu_bar_menu_for_tag(
    const QPlatformMenuBar *self,
    unsigned long long tag) {
  return self->menuForTag(static_cast<quintptr>(tag));
}

//  QPlatformMenu *QPlatformMenuBar::createMenu() const: Qt's own on an
//      object of Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_cute_platform_menu_bar_create_menu(
    const QPlatformMenuBar *self) {
  if (dynamic_cast<const CuteQPlatformMenuBar *>(self))
    return cuteHasTheme() ? self->QPlatformMenuBar::createMenu()
                          : nullptr;
  return self->createMenu();
}

//  a Python function taken by a CuteQPlatformMenuBar, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformMenuBar(
    QPlatformMenuBar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformMenuBar *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformMenuBar, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformMenuBar() {
  return &QPlatformMenuBar::staticMetaObject;
}
