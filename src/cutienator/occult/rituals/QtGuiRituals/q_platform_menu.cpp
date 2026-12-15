//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformMenu: the menu Qt's platform has behind a QMenu, as macOS has
//  one for each menu of the bar at the top of its screen. Qt declares it in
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

//  An item that shows nothing, for a QMenu where 'createMenuItem' of a
//  class of Python raised: QMenu fills in what it is given without looking,
//  and what was raised is raised once it has.
class CuteBlankMenuItem : public QPlatformMenuItem {
public:
  void setText(const QString &) override {}
  void setIcon(const QIcon &) override {}
  void setMenu(QPlatformMenu *) override {}
  void setVisible(bool) override {}
  void setIsSeparator(bool) override {}
  void setFont(const QFont &) override {}
  void setRole(MenuRole) override {}
  void setCheckable(bool) override {}
  void setChecked(bool) override {}
#if QT_CONFIG(shortcut)
  void setShortcut(const QKeySequence &) override {}
#endif
  void setEnabled(bool) override {}
  void setIconSize(int) override {}
};

//  A QPlatformMenu that Python can take functions over in. Every one Python
//  makes is of this class. Each function below asks the Python function
//  handed over for it, and runs Qt's own without one. An abstract method has
//  none of Qt's, and does nothing without one.
class CuteQPlatformMenu : public QPlatformMenu {
public:
  void *taken[27] = {};

  bool take(const char *key, void *call) {
    static const char *const keys[] = {
        "_ZN13QPlatformMenu14insertMenuItemEP17QPlatformMenuItemS1_",
        "_ZN13QPlatformMenu14removeMenuItemEP17QPlatformMenuItem",
        "_ZN13QPlatformMenu12syncMenuItemEP17QPlatformMenuItem",
        "_ZN13QPlatformMenu25syncSeparatorsCollapsibleEb",
        "_ZN13QPlatformMenu6setTagEy",
        "_ZNK13QPlatformMenu3tagEv",
        "_ZN13QPlatformMenu7setTextERK7QString",
        "_ZN13QPlatformMenu7setIconERK5QIcon",
        "_ZN13QPlatformMenu10setEnabledEb",
        "_ZNK13QPlatformMenu9isEnabledEv",
        "_ZN13QPlatformMenu10setVisibleEb",
        "_ZN13QPlatformMenu15setMinimumWidthEi",
        "_ZN13QPlatformMenu7setFontERK5QFont",
        "_ZN13QPlatformMenu11setMenuTypeENS_8MenuTypeE",
        "_ZN13QPlatformMenu9showPopupEPK7QWindowRK5QRectPK17QPlatform"
        "MenuItem",
        "_ZN13QPlatformMenu7dismissEv",
        "_ZNK13QPlatformMenu10menuItemAtEi",
        "_ZNK13QPlatformMenu14menuItemForTagEy",
        "_ZNK13QPlatformMenu14createMenuItemEv",
        "_ZNK13QPlatformMenu13createSubMenuEv",
        "_ZN7QObject5eventEP6QEvent",
        "_ZN7QObject11eventFilterEPS_P6QEvent",
        "_ZN7QObject10timerEventEP11QTimerEvent",
        "_ZN7QObject10childEventEP11QChildEvent",
        "_ZN7QObject11customEventEP6QEvent",
        "_ZN7QObject13connectNotifyERK11QMetaMethod",
        "_ZN7QObject16disconnectNotifyERK11QMetaMethod",
    };
    for (int place = 0; place < 27; ++place) {
      if (std::strcmp(key, keys[place])) continue;
      taken[place] = call;
      return true;
    }
    return false;
  }

  //  void QPlatformMenu::insertMenuItem(QPlatformMenuItem *menuItem,
  //      QPlatformMenuItem *before)
  void insertMenuItem(
      QPlatformMenuItem *menuItem,
      QPlatformMenuItem *before) override {
    if (taken[0]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QPlatformMenuItem *,
          QPlatformMenuItem *,
          int *)>(taken[0]);
      call(this, menuItem, before, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenu::removeMenuItem(QPlatformMenuItem *menuItem)
  void removeMenuItem(QPlatformMenuItem *menuItem) override {
    if (taken[1]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QPlatformMenuItem *,
          int *)>(taken[1]);
      call(this, menuItem, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenu::syncMenuItem(QPlatformMenuItem *menuItem)
  void syncMenuItem(QPlatformMenuItem *menuItem) override {
    if (taken[2]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QPlatformMenuItem *,
          int *)>(taken[2]);
      call(this, menuItem, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenu::syncSeparatorsCollapsible(bool enable)
  void syncSeparatorsCollapsible(bool enable) override {
    if (taken[3]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[3]);
      call(this, enable, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenu::setTag(quintptr tag)
  void setTag(quintptr tag) override {
    if (taken[4]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          unsigned long long,
          int *)>(taken[4]);
      call(this, tag, &handled);
      if (handled) return;
    }
    QPlatformMenu::setTag(tag);
  }

  //  quintptr QPlatformMenu::tag() const
  quintptr tag() const override {
    if (taken[5]) {
      int handled = 0;
      const auto call = reinterpret_cast<unsigned long long (*)(
          const void *,
          int *)>(taken[5]);
      const auto given = call(this, &handled);
      if (handled) return static_cast<quintptr>(given);
    }
    return QPlatformMenu::tag();
  }

  //  void QPlatformMenu::setText(const QString &text)
  void setText(const QString &text) override {
    if (taken[6]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QString *,
          int *)>(taken[6]);
      call(this, &text, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenu::setIcon(const QIcon &icon)
  void setIcon(const QIcon &icon) override {
    if (taken[7]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QIcon *,
          int *)>(taken[7]);
      call(this, &icon, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenu::setEnabled(bool enabled)
  void setEnabled(bool enabled) override {
    if (taken[8]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[8]);
      call(this, enabled, &handled);
      if (handled) return;
    }
  }

  //  bool QPlatformMenu::isEnabled() const
  bool isEnabled() const override {
    if (taken[9]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *,
          int *)>(taken[9]);
      const auto given = call(this, &handled);
      if (handled) return given;
    }
    return QPlatformMenu::isEnabled();
  }

  //  void QPlatformMenu::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[10]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[10]);
      call(this, visible, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenu::setMinimumWidth(int width)
  void setMinimumWidth(int width) override {
    if (taken[11]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          int,
          int *)>(taken[11]);
      call(this, width, &handled);
      if (handled) return;
    }
    QPlatformMenu::setMinimumWidth(width);
  }

  //  void QPlatformMenu::setFont(const QFont &font)
  void setFont(const QFont &font) override {
    if (taken[12]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QFont *,
          int *)>(taken[12]);
      call(this, &font, &handled);
      if (handled) return;
    }
    QPlatformMenu::setFont(font);
  }

  //  void QPlatformMenu::setMenuType(MenuType type)
  void setMenuType(MenuType type) override {
    if (taken[13]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          int,
          int *)>(taken[13]);
      call(this, static_cast<int>(type), &handled);
      if (handled) return;
    }
    QPlatformMenu::setMenuType(type);
  }

  //  void QPlatformMenu::showPopup(const QWindow *parentWindow, const QRect
  //      &targetRect, const QPlatformMenuItem *item)
  void showPopup(
      const QWindow *parentWindow,
      const QRect &targetRect,
      const QPlatformMenuItem *item) override {
    if (taken[14]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QWindow *,
          const QRect *,
          const QPlatformMenuItem *,
          int *)>(taken[14]);
      call(this, parentWindow, &targetRect, item, &handled);
      if (handled) return;
    }
    QPlatformMenu::showPopup(parentWindow, targetRect, item);
  }

  //  void QPlatformMenu::dismiss()
  void dismiss() override {
    if (taken[15]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          int *)>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QPlatformMenu::dismiss();
  }

  //  QPlatformMenuItem *QPlatformMenu::menuItemAt(int position) const
  QPlatformMenuItem *menuItemAt(int position) const override {
    if (taken[16]) {
      int handled = 0;
      const auto call = reinterpret_cast<QPlatformMenuItem *(*)(
          const void *,
          int,
          int *)>(taken[16]);
      const auto given = call(this, position, &handled);
      if (handled) return given;
    }
    return nullptr;
  }

  //  QPlatformMenuItem *QPlatformMenu::menuItemForTag(quintptr tag) const
  QPlatformMenuItem *menuItemForTag(quintptr tag) const override {
    if (taken[17]) {
      int handled = 0;
      const auto call = reinterpret_cast<QPlatformMenuItem *(*)(
          const void *,
          unsigned long long,
          int *)>(taken[17]);
      const auto given = call(this, tag, &handled);
      if (handled) return given;
    }
    return nullptr;
  }

  //  QPlatformMenuItem *QPlatformMenu::createMenuItem() const
  QPlatformMenuItem *createMenuItem() const override {
    QPlatformMenuItem *given = nullptr;
    if (taken[18]) {
      int handled = 0;
      const auto call = reinterpret_cast<QPlatformMenuItem *(*)(
          const void *, int *)>(taken[18]);
      given = call(this, &handled);
      if (!handled) given = nullptr;
    } else if (cuteHasTheme()) {
      given = QPlatformMenu::createMenuItem();
    }
    if (given) return given;
    given = new CuteBlankMenuItem;
    given->setParent(const_cast<CuteQPlatformMenu *>(this));
    return given;
  }

  //  QPlatformMenu *QPlatformMenu::createSubMenu() const
  QPlatformMenu *createSubMenu() const override {
    if (taken[19]) {
      int handled = 0;
      const auto call = reinterpret_cast<QPlatformMenu *(*)(
          const void *, int *)>(taken[19]);
      QPlatformMenu *given = call(this, &handled);
      return handled ? given : nullptr;
    }
    return cuteHasTheme() ? QPlatformMenu::createSubMenu() : nullptr;
  }

  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QEvent *, int *)>(taken[20]);
      const bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }

  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[21]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QObject *, QEvent *, int *)>(taken[21]);
      const bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }

  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QTimerEvent *, int *)>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }

  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QChildEvent *, int *)>(taken[23]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }

  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QEvent *, int *)>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }

  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[25]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[25]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }

  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[26]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[26]);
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
    return cuteClassMeta ? cuteClassMeta : QPlatformMenu::metaObject();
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
    return QPlatformMenu::qt_metacall(kind, index, arguments);
  }
};

//  const QMetaObject *QPlatformMenu::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_platform_menu_meta_object(
    const QPlatformMenu *self) {
  return self->metaObject();
}

//  static QString QPlatformMenu::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_menu_tr(const char *s, const char *c, int n) {
  return new QString(QPlatformMenu::tr(s, c, n));
}

//  QPlatformMenu::QPlatformMenu()
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_cute_platform_menu_new() {
  return new CuteQPlatformMenu;
}

//  void QPlatformMenu::insertMenuItem(QPlatformMenuItem *menuItem,
//      QPlatformMenuItem *before)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_insert_menu_item(
    QPlatformMenu *self,
    QPlatformMenuItem *menuItem,
    QPlatformMenuItem *before) {
  self->insertMenuItem(menuItem, before);
}

//  void QPlatformMenu::removeMenuItem(QPlatformMenuItem *menuItem)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_remove_menu_item(
    QPlatformMenu *self,
    QPlatformMenuItem *menuItem) {
  self->removeMenuItem(menuItem);
}

//  void QPlatformMenu::syncMenuItem(QPlatformMenuItem *menuItem)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_sync_menu_item(
    QPlatformMenu *self,
    QPlatformMenuItem *menuItem) {
  self->syncMenuItem(menuItem);
}

//  void QPlatformMenu::syncSeparatorsCollapsible(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_sync_separators_collapsible(
    QPlatformMenu *self,
    bool enable) {
  self->syncSeparatorsCollapsible(enable);
}

//  void QPlatformMenu::setTag(quintptr tag): Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_tag(
    QPlatformMenu *self,
    unsigned long long tag) {
  if (dynamic_cast<CuteQPlatformMenu *>(self)) {
    self->QPlatformMenu::setTag(static_cast<quintptr>(tag));
    return;
  }
  self->setTag(static_cast<quintptr>(tag));
}

//  quintptr QPlatformMenu::tag() const: Qt's own on an object of Python's,
//      which a 'super()' asks
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_platform_menu_tag(const QPlatformMenu *self) {
  if (dynamic_cast<const CuteQPlatformMenu *>(self))
    return self->QPlatformMenu::tag();
  return self->tag();
}

//  void QPlatformMenu::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_text(
    QPlatformMenu *self,
    const QString *text) {
  self->setText(*text);
}

//  void QPlatformMenu::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_icon(
    QPlatformMenu *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  void QPlatformMenu::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_enabled(
    QPlatformMenu *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  bool QPlatformMenu::isEnabled() const: Qt's own on an object of Python's,
//      which a 'super()' asks
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_menu_is_enabled(const QPlatformMenu *self) {
  if (dynamic_cast<const CuteQPlatformMenu *>(self))
    return self->QPlatformMenu::isEnabled();
  return self->isEnabled();
}

//  void QPlatformMenu::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_visible(
    QPlatformMenu *self,
    bool visible) {
  self->setVisible(visible);
}

//  void QPlatformMenu::setMinimumWidth(int width): Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_minimum_width(
    QPlatformMenu *self,
    int width) {
  if (dynamic_cast<CuteQPlatformMenu *>(self)) {
    self->QPlatformMenu::setMinimumWidth(width);
    return;
  }
  self->setMinimumWidth(width);
}

//  void QPlatformMenu::setFont(const QFont &font): Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_font(
    QPlatformMenu *self,
    const QFont *font) {
  if (dynamic_cast<CuteQPlatformMenu *>(self)) {
    self->QPlatformMenu::setFont(*font);
    return;
  }
  self->setFont(*font);
}

//  void QPlatformMenu::setMenuType(MenuType type): Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_set_menu_type(QPlatformMenu *self, int type) {
  if (dynamic_cast<CuteQPlatformMenu *>(self)) {
    self->QPlatformMenu::setMenuType(
        static_cast<QPlatformMenu::MenuType>(type));
    return;
  }
  self->setMenuType(static_cast<QPlatformMenu::MenuType>(type));
}

//  void QPlatformMenu::showPopup(const QWindow *parentWindow, const QRect
//      &targetRect, const QPlatformMenuItem *item): Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_show_popup(
    QPlatformMenu *self,
    const QWindow *parentWindow,
    const QRect *targetRect,
    const QPlatformMenuItem *item) {
  if (dynamic_cast<CuteQPlatformMenu *>(self)) {
    self->QPlatformMenu::showPopup(parentWindow, *targetRect, item);
    return;
  }
  self->showPopup(parentWindow, *targetRect, item);
}

//  void QPlatformMenu::dismiss(): Qt's own on an object of Python's, which a
//      'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_dismiss(QPlatformMenu *self) {
  if (dynamic_cast<CuteQPlatformMenu *>(self)) {
    self->QPlatformMenu::dismiss();
    return;
  }
  self->dismiss();
}

//  QPlatformMenuItem *QPlatformMenu::menuItemAt(int position) const
extern "C" Q_DECL_EXPORT
QPlatformMenuItem *ritual_cute_platform_menu_menu_item_at(
    const QPlatformMenu *self,
    int position) {
  return self->menuItemAt(position);
}

//  QPlatformMenuItem *QPlatformMenu::menuItemForTag(quintptr tag) const
extern "C" Q_DECL_EXPORT
QPlatformMenuItem *ritual_cute_platform_menu_menu_item_for_tag(
    const QPlatformMenu *self,
    unsigned long long tag) {
  return self->menuItemForTag(static_cast<quintptr>(tag));
}

//  QPlatformMenuItem *QPlatformMenu::createMenuItem() const: Qt's own on an
//      object of Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
QPlatformMenuItem *ritual_cute_platform_menu_create_menu_item(
    const QPlatformMenu *self) {
  if (dynamic_cast<const CuteQPlatformMenu *>(self))
    return cuteHasTheme() ? self->QPlatformMenu::createMenuItem()
                          : nullptr;
  return self->createMenuItem();
}

//  QPlatformMenu *QPlatformMenu::createSubMenu() const: Qt's own on an
//      object of Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
QPlatformMenu *ritual_cute_platform_menu_create_sub_menu(
    const QPlatformMenu *self) {
  if (dynamic_cast<const CuteQPlatformMenu *>(self))
    return cuteHasTheme() ? self->QPlatformMenu::createSubMenu()
                          : nullptr;
  return self->createSubMenu();
}

//  void QPlatformMenu::aboutToShow()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_about_to_show(QPlatformMenu *self) {
  self->aboutToShow();
}

//  void QPlatformMenu::aboutToHide()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_about_to_hide(QPlatformMenu *self) {
  self->aboutToHide();
}

//  a Python function taken by a CuteQPlatformMenu, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformMenu(
    QPlatformMenu *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformMenu *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformMenu, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformMenu() {
  return &QPlatformMenu::staticMetaObject;
}
