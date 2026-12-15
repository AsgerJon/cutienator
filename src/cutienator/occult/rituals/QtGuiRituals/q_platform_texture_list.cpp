//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformTextureList: the textures QPlatformBackingStore::rhiFlush lays
//  over and under the picture of a window. Qt declares it in
//  'qpa/qplatformbackingstore.h'. The dev tooling writes no ritual file for
//  a class of that folder.
#include <QtGui/qpa/qplatformbackingstore.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/rhi/qrhi.h>
#include <cstring>

//  A QPlatformTextureList that Python can take functions over in. Every one
//  Python makes is of this class. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
class CuteQPlatformTextureList : public QPlatformTextureList {
public:
  using QPlatformTextureList::QPlatformTextureList;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
    return false;
  }

  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QEvent *, int *)>(taken[0]);
      const bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }

  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      const auto call = reinterpret_cast<bool (*)(
          const void *, QObject *, QEvent *, int *)>(taken[1]);
      const bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }

  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QTimerEvent *, int *)>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }

  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QChildEvent *, int *)>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }

  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, QEvent *, int *)>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }

  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }

  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      const auto call = reinterpret_cast<void (*)(
          const void *, const QMetaMethod *, int *)>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta
                         : QPlatformTextureList::metaObject();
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
    return QPlatformTextureList::qt_metacall(kind, index, arguments);
  }
};

//  const QMetaObject *QPlatformTextureList::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_cute_platform_texture_list_meta_object(
    const QPlatformTextureList *self) {
  return self->metaObject();
}

//  static QString QPlatformTextureList::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_platform_texture_list_tr(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformTextureList::tr(s, c, n));
}

//  QPlatformTextureList::QPlatformTextureList(QObject *parent)
extern "C" Q_DECL_EXPORT
QPlatformTextureList *ritual_cute_platform_texture_list_new(
    QObject *parent) {
  return new CuteQPlatformTextureList(parent);
}

//  int QPlatformTextureList::count() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_texture_list_count(
    const QPlatformTextureList *self) {
  return self->count();
}

//  bool QPlatformTextureList::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_texture_list_is_empty(
    const QPlatformTextureList *self) {
  return self->isEmpty();
}

//  QRhiTexture *QPlatformTextureList::texture(int index) const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_platform_texture_list_texture(
    const QPlatformTextureList *self,
    int index) {
  return self->texture(index);
}

//  QRhiTexture *QPlatformTextureList::textureExtra(int index) const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_platform_texture_list_texture_extra(
    const QPlatformTextureList *self,
    int index) {
  return self->textureExtra(index);
}

//  QRect QPlatformTextureList::geometry(int index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_texture_list_geometry(
    const QPlatformTextureList *self,
    int index) {
  return new QRect(self->geometry(index));
}

//  QRect QPlatformTextureList::clipRect(int index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_cute_platform_texture_list_clip_rect(
    const QPlatformTextureList *self,
    int index) {
  return new QRect(self->clipRect(index));
}

//  void *QPlatformTextureList::source(int index)
extern "C" Q_DECL_EXPORT
void *ritual_cute_platform_texture_list_source(
    QPlatformTextureList *self,
    int index) {
  return self->source(index);
}

//  Flags QPlatformTextureList::flags(int index) const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_texture_list_flags(
    const QPlatformTextureList *self,
    int index) {
  return static_cast<int>(self->flags(index).toInt());
}

//  void QPlatformTextureList::lock(bool on)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_texture_list_lock(
    QPlatformTextureList *self,
    bool on) {
  self->lock(on);
}

//  bool QPlatformTextureList::isLocked() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_texture_list_is_locked(
    const QPlatformTextureList *self) {
  return self->isLocked();
}

//  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
//      *texture, const QRect &geometry, const QRect &clipRect, Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_texture_list_append_texture(
    QPlatformTextureList *self,
    unsigned long long source,
    QRhiTexture *texture,
    const QRect *geometry,
    const QRect *clipRect,
    int flags) {
  self->appendTexture(
      reinterpret_cast<void *>(static_cast<quintptr>(source)),
      texture, *geometry, *clipRect,
      QPlatformTextureList::Flags::fromInt(flags));
}

//  void QPlatformTextureList::appendTexture(void *source, QRhiTexture
//      *textureLeft, QRhiTexture *textureRight, const QRect &geometry, const
//      QRect &clipRect, Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_texture_list_append_textures(
    QPlatformTextureList *self,
    unsigned long long source,
    QRhiTexture *textureLeft,
    QRhiTexture *textureRight,
    const QRect *geometry,
    const QRect *clipRect,
    int flags) {
  self->appendTexture(
      reinterpret_cast<void *>(static_cast<quintptr>(source)),
      textureLeft, textureRight, *geometry, *clipRect,
      QPlatformTextureList::Flags::fromInt(flags));
}

//  void QPlatformTextureList::clear()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_texture_list_clear(QPlatformTextureList *self) {
  self->clear();
}

//  void QPlatformTextureList::locked(bool on)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_texture_list_locked(
    QPlatformTextureList *self,
    bool on) {
  self->locked(on);
}

//  a Python function taken by a CuteQPlatformTextureList, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformTextureList(
    QPlatformTextureList *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformTextureList *>(self)->take(
      key, call);
}

//  the method list moc wrote for QPlatformTextureList, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformTextureList() {
  return &QPlatformTextureList::staticMetaObject;
}
