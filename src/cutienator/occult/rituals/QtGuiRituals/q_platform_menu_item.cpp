//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformMenuItem: one entry of the menu Qt's platform has behind a
//  QMenu, as macOS has one for each entry of the bar at the top of its
//  screen. Qt declares it in 'qpa/qplatformmenu.h'. The dev tooling writes
//  no ritual file for a class of that folder.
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

//  A QPlatformMenuItem that Python can take functions over in. Every one
//  Python makes is of this class. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. An abstract
//  method has none of Qt's, and does nothing without one.
class CuteQPlatformMenuItem : public QPlatformMenuItem {
public:
  void *taken[23] = {};

  bool take(const char *key, void *call) {
    static const char *const keys[] = {
        "_ZN17QPlatformMenuItem6setTagEy",
        "_ZNK17QPlatformMenuItem3tagEv",
        "_ZN17QPlatformMenuItem7setTextERK7QString",
        "_ZN17QPlatformMenuItem7setIconERK5QIcon",
        "_ZN17QPlatformMenuItem7setMenuEP13QPlatformMenu",
        "_ZN17QPlatformMenuItem10setVisibleEb",
        "_ZN17QPlatformMenuItem14setIsSeparatorEb",
        "_ZN17QPlatformMenuItem7setFontERK5QFont",
        "_ZN17QPlatformMenuItem7setRoleENS_8MenuRoleE",
        "_ZN17QPlatformMenuItem12setCheckableEb",
        "_ZN17QPlatformMenuItem10setCheckedEb",
        "_ZN17QPlatformMenuItem11setShortcutERK12QKeySequence",
        "_ZN17QPlatformMenuItem10setEnabledEb",
        "_ZN17QPlatformMenuItem11setIconSizeEi",
        "_ZN17QPlatformMenuItem17setNativeContentsEy",
        "_ZN17QPlatformMenuItem20setHasExclusiveGroupEb",
        "_ZN7QObject5eventEP6QEvent",
        "_ZN7QObject11eventFilterEPS_P6QEvent",
        "_ZN7QObject10timerEventEP11QTimerEvent",
        "_ZN7QObject10childEventEP11QChildEvent",
        "_ZN7QObject11customEventEP6QEvent",
        "_ZN7QObject13connectNotifyERK11QMetaMethod",
        "_ZN7QObject16disconnectNotifyERK11QMetaMethod",
    };
    for (int place = 0; place < 23; ++place) {
      if (std::strcmp(key, keys[place])) continue;
      taken[place] = call;
      return true;
    }
    return false;
  }

  //  void QPlatformMenuItem::setTag(quintptr tag)
  void setTag(quintptr tag) override {
    if (taken[0]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          unsigned long long,
          int *)>(taken[0]);
      call(this, tag, &handled);
      if (handled) return;
    }
    QPlatformMenuItem::setTag(tag);
  }

  //  quintptr QPlatformMenuItem::tag() const
  quintptr tag() const override {
    if (taken[1]) {
      int handled = 0;
      const auto call = reinterpret_cast<unsigned long long (*)(
          const void *,
          int *)>(taken[1]);
      const auto given = call(this, &handled);
      if (handled) return static_cast<quintptr>(given);
    }
    return QPlatformMenuItem::tag();
  }

  //  void QPlatformMenuItem::setText(const QString &text)
  void setText(const QString &text) override {
    if (taken[2]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QString *,
          int *)>(taken[2]);
      call(this, &text, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setIcon(const QIcon &icon)
  void setIcon(const QIcon &icon) override {
    if (taken[3]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QIcon *,
          int *)>(taken[3]);
      call(this, &icon, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setMenu(QPlatformMenu *menu)
  void setMenu(QPlatformMenu *menu) override {
    if (taken[4]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          QPlatformMenu *,
          int *)>(taken[4]);
      call(this, menu, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setVisible(bool isVisible)
  void setVisible(bool isVisible) override {
    if (taken[5]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[5]);
      call(this, isVisible, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setIsSeparator(bool isSeparator)
  void setIsSeparator(bool isSeparator) override {
    if (taken[6]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[6]);
      call(this, isSeparator, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setFont(const QFont &font)
  void setFont(const QFont &font) override {
    if (taken[7]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QFont *,
          int *)>(taken[7]);
      call(this, &font, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setRole(MenuRole role)
  void setRole(MenuRole role) override {
    if (taken[8]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          int,
          int *)>(taken[8]);
      call(this, static_cast<int>(role), &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setCheckable(bool checkable)
  void setCheckable(bool checkable) override {
    if (taken[9]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[9]);
      call(this, checkable, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setChecked(bool isChecked)
  void setChecked(bool isChecked) override {
    if (taken[10]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[10]);
      call(this, isChecked, &handled);
      if (handled) return;
    }
  }

#if QT_CONFIG(shortcut)
  //  void QPlatformMenuItem::setShortcut(const QKeySequence &shortcut)
  void setShortcut(const QKeySequence &shortcut) override {
    if (taken[11]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          const QKeySequence *,
          int *)>(taken[11]);
      call(this, &shortcut, &handled);
      if (handled) return;
    }
  }
#endif

  //  void QPlatformMenuItem::setEnabled(bool enabled)
  void setEnabled(bool enabled) override {
    if (taken[12]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[12]);
      call(this, enabled, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setIconSize(int size)
  void setIconSize(int size) override {
    if (taken[13]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          int,
          int *)>(taken[13]);
      call(this, size, &handled);
      if (handled) return;
    }
  }

  //  void QPlatformMenuItem::setNativeContents(WId item)
  void setNativeContents(WId item) override {
    if (taken[14]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          unsigned long long,
          int *)>(taken[14]);
      call(this, item, &handled);
      if (handled) return;
    }
    QPlatformMenuItem::setNativeContents(item);
  }

  //  void QPlatformMenuItem::setHasExclusiveGroup(bool hasExclusiveGroup)
  void setHasExclusiveGroup(bool hasExclusiveGroup) override {
    if (taken[15]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *,
          bool,
          int *)>(taken[15]);
      call(this, hasExclusiveGroup, &handled);
      if (handled) return;
    }
    QPlatformMenuItem::setHasExclusiveGroup(hasExclusiveGroup);
  }

  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[16]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QEvent *, int *)>(taken[16]);
      const bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }

  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[17]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QObject *, QEvent *, int *)>(taken[17]);
      const bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }

  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QTimerEvent *, int *)>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }

  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[19]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QChildEvent *, int *)>(taken[19]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }

  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QEvent *, int *)>(taken[20]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }

  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[21]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }

  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[22]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[22]);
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
    return cuteClassMeta ? cuteClassMeta : QPlatformMenuItem::metaObject();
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
    return QPlatformMenuItem::qt_metacall(kind, index, arguments);
  }
};

//  const QMetaObject *QPlatformMenuItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_platform_menu_item_meta_object(
    const QPlatformMenuItem *self) {
  return self->metaObject();
}

//  static QString QPlatformMenuItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_menu_item_tr(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformMenuItem::tr(s, c, n));
}

//  QPlatformMenuItem::QPlatformMenuItem()
extern "C" Q_DECL_EXPORT
QPlatformMenuItem *ritual_cute_platform_menu_item_new() {
  return new CuteQPlatformMenuItem;
}

//  void QPlatformMenuItem::setTag(quintptr tag): Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_tag(
    QPlatformMenuItem *self,
    unsigned long long tag) {
  if (dynamic_cast<CuteQPlatformMenuItem *>(self)) {
    self->QPlatformMenuItem::setTag(static_cast<quintptr>(tag));
    return;
  }
  self->setTag(static_cast<quintptr>(tag));
}

//  quintptr QPlatformMenuItem::tag() const: Qt's own on an object of
//      Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_platform_menu_item_tag(
    const QPlatformMenuItem *self) {
  if (dynamic_cast<const CuteQPlatformMenuItem *>(self))
    return self->QPlatformMenuItem::tag();
  return self->tag();
}

//  void QPlatformMenuItem::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_text(
    QPlatformMenuItem *self,
    const QString *text) {
  self->setText(*text);
}

//  void QPlatformMenuItem::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_icon(
    QPlatformMenuItem *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  void QPlatformMenuItem::setMenu(QPlatformMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_menu(
    QPlatformMenuItem *self,
    QPlatformMenu *menu) {
  self->setMenu(menu);
}

//  void QPlatformMenuItem::setVisible(bool isVisible)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_visible(
    QPlatformMenuItem *self,
    bool isVisible) {
  self->setVisible(isVisible);
}

//  void QPlatformMenuItem::setIsSeparator(bool isSeparator)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_is_separator(
    QPlatformMenuItem *self,
    bool isSeparator) {
  self->setIsSeparator(isSeparator);
}

//  void QPlatformMenuItem::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_font(
    QPlatformMenuItem *self,
    const QFont *font) {
  self->setFont(*font);
}

//  void QPlatformMenuItem::setRole(MenuRole role)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_role(
    QPlatformMenuItem *self,
    int role) {
  self->setRole(static_cast<QPlatformMenuItem::MenuRole>(role));
}

//  void QPlatformMenuItem::setCheckable(bool checkable)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_checkable(
    QPlatformMenuItem *self,
    bool checkable) {
  self->setCheckable(checkable);
}

//  void QPlatformMenuItem::setChecked(bool isChecked)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_checked(
    QPlatformMenuItem *self,
    bool isChecked) {
  self->setChecked(isChecked);
}

#if QT_CONFIG(shortcut)
//  void QPlatformMenuItem::setShortcut(const QKeySequence &shortcut)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_shortcut(
    QPlatformMenuItem *self,
    const QKeySequence *shortcut) {
  self->setShortcut(*shortcut);
}
#endif

//  void QPlatformMenuItem::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_enabled(
    QPlatformMenuItem *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  void QPlatformMenuItem::setIconSize(int size)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_icon_size(
    QPlatformMenuItem *self,
    int size) {
  self->setIconSize(size);
}

//  void QPlatformMenuItem::setNativeContents(WId item): Qt's own on an
//      object of Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_native_contents(
    QPlatformMenuItem *self,
    unsigned long long item) {
  if (dynamic_cast<CuteQPlatformMenuItem *>(self)) {
    self->QPlatformMenuItem::setNativeContents(static_cast<WId>(item));
    return;
  }
  self->setNativeContents(static_cast<WId>(item));
}

//  void QPlatformMenuItem::setHasExclusiveGroup(bool hasExclusiveGroup):
//      Qt's own on an object of Python's, which a 'super()' asks
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_set_has_exclusive_group(
    QPlatformMenuItem *self,
    bool hasExclusiveGroup) {
  if (dynamic_cast<CuteQPlatformMenuItem *>(self)) {
    self->QPlatformMenuItem::setHasExclusiveGroup(hasExclusiveGroup);
    return;
  }
  self->setHasExclusiveGroup(hasExclusiveGroup);
}

//  void QPlatformMenuItem::activated()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_activated(QPlatformMenuItem *self) {
  self->activated();
}

//  void QPlatformMenuItem::hovered()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_menu_item_hovered(QPlatformMenuItem *self) {
  self->hovered();
}

//  a Python function taken by a CuteQPlatformMenuItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformMenuItem(
    QPlatformMenuItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformMenuItem *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformMenuItem, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformMenuItem() {
  return &QPlatformMenuItem::staticMetaObject;
}
