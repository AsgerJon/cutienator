//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandkeymap.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWaylandCompositor/qwaylandkeymap.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  A QWaylandKeymap that Python can take functions over in. Every QWaylandKeymap
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandKeymapCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandKeymapCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeymapCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeymapCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeymapCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeymapCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeymapCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandKeymap : public QWaylandKeymap {
public:
  using QWaylandKeymap::QWaylandKeymap;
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
      CuteQWaylandKeymapCall0 call = reinterpret_cast<CuteQWaylandKeymapCall0>(taken[0]);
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
      CuteQWaylandKeymapCall1 call = reinterpret_cast<CuteQWaylandKeymapCall1>(taken[1]);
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
      CuteQWaylandKeymapCall2 call = reinterpret_cast<CuteQWaylandKeymapCall2>(taken[2]);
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
      CuteQWaylandKeymapCall3 call = reinterpret_cast<CuteQWaylandKeymapCall3>(taken[3]);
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
      CuteQWaylandKeymapCall4 call = reinterpret_cast<CuteQWaylandKeymapCall4>(taken[4]);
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
      CuteQWaylandKeymapCall5 call = reinterpret_cast<CuteQWaylandKeymapCall5>(taken[5]);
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
      CuteQWaylandKeymapCall6 call = reinterpret_cast<CuteQWaylandKeymapCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandKeymap::metaObject();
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
    return QWaylandKeymap::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandKeymap::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QWaylandKeymap10metaObjectEv(
    const QWaylandKeymap *self) {
  return self->metaObject();
}

//  void *QWaylandKeymap::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QWaylandKeymap11qt_metacastEPKc(
    QWaylandKeymap *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandKeymap::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QWaylandKeymap11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandKeymap *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandKeymap::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QWaylandKeymap2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandKeymap::tr(s, c, n));
}

//  QWaylandKeymapPrivate *QWaylandKeymap::d_func()
extern "C" Q_DECL_EXPORT
QWaylandKeymapPrivate *ritual_ZN14QWaylandKeymap6d_funcEv(
    QWaylandKeymap *self) {
  return self->d_func();
}

//  const QWaylandKeymapPrivate *QWaylandKeymap::d_func() const
extern "C" Q_DECL_EXPORT
const QWaylandKeymapPrivate *ritual_ZNK14QWaylandKeymap6d_funcEv(
    const QWaylandKeymap *self) {
  return self->d_func();
}

#if QT_CONFIG(wayland_compositor_quick)
//  QQmlListProperty<QObject> QWaylandKeymap::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN14QWaylandKeymap4dataEv(
    QWaylandKeymap *self) {
  return new QQmlListProperty<QObject>(self->data());
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  void QWaylandKeymap::appendFunction(QQmlListProperty<QObject> *list,
//      QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap14appendFunctionEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *list,
    QObject *object) {
  QWaylandKeymap::appendFunction(list, object);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  qsizetype QWaylandKeymap::countFunction(QQmlListProperty<QObject> *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN14QWaylandKeymap13countFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  return QWaylandKeymap::countFunction(list);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  QObject *QWaylandKeymap::atFunction(QQmlListProperty<QObject> *list,
//      qsizetype index)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN14QWaylandKeymap10atFunctionEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *list,
    qsizetype index) {
  return QWaylandKeymap::atFunction(list, index);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  void QWaylandKeymap::clearFunction(QQmlListProperty<QObject> *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap13clearFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  QWaylandKeymap::clearFunction(list);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  QWaylandKeymap::QWaylandKeymap(const QString &layout, const QString
//      &variant, const QString &options, const QString &model, const QString
//      &rules, QObject *parent)
extern "C" Q_DECL_EXPORT
QWaylandKeymap *ritual_ZN14QWaylandKeymapC1ERK7QStringS2_S2_S2_S2_P7QObject(
    const QString *layout,
    const QString *variant,
    const QString *options,
    const QString *model,
    const QString *rules,
    QObject *parent) {
  return new CuteQWaylandKeymap(
      *layout,
      *variant,
      *options,
      *model,
      *rules,
      parent);
}

//  QString QWaylandKeymap::layout() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QWaylandKeymap6layoutEv(const QWaylandKeymap *self) {
  return new QString(self->layout());
}

//  void QWaylandKeymap::setLayout(const QString &layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap9setLayoutERK7QString(
    QWaylandKeymap *self,
    const QString *layout) {
  self->setLayout(*layout);
}

//  QString QWaylandKeymap::variant() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QWaylandKeymap7variantEv(const QWaylandKeymap *self) {
  return new QString(self->variant());
}

//  void QWaylandKeymap::setVariant(const QString &variant)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap10setVariantERK7QString(
    QWaylandKeymap *self,
    const QString *variant) {
  self->setVariant(*variant);
}

//  QString QWaylandKeymap::options() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QWaylandKeymap7optionsEv(const QWaylandKeymap *self) {
  return new QString(self->options());
}

//  void QWaylandKeymap::setOptions(const QString &options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap10setOptionsERK7QString(
    QWaylandKeymap *self,
    const QString *options) {
  self->setOptions(*options);
}

//  QString QWaylandKeymap::rules() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QWaylandKeymap5rulesEv(const QWaylandKeymap *self) {
  return new QString(self->rules());
}

//  void QWaylandKeymap::setRules(const QString &rules)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap8setRulesERK7QString(
    QWaylandKeymap *self,
    const QString *rules) {
  self->setRules(*rules);
}

//  QString QWaylandKeymap::model() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QWaylandKeymap5modelEv(const QWaylandKeymap *self) {
  return new QString(self->model());
}

//  void QWaylandKeymap::setModel(const QString &model)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap8setModelERK7QString(
    QWaylandKeymap *self,
    const QString *model) {
  self->setModel(*model);
}

//  void QWaylandKeymap::layoutChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap13layoutChangedEv(QWaylandKeymap *self) {
  self->layoutChanged();
}

//  void QWaylandKeymap::variantChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap14variantChangedEv(QWaylandKeymap *self) {
  self->variantChanged();
}

//  void QWaylandKeymap::optionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap14optionsChangedEv(QWaylandKeymap *self) {
  self->optionsChanged();
}

//  void QWaylandKeymap::rulesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap12rulesChangedEv(QWaylandKeymap *self) {
  self->rulesChanged();
}

//  void QWaylandKeymap::modelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QWaylandKeymap12modelChangedEv(QWaylandKeymap *self) {
  self->modelChanged();
}

//  a Python function taken by a CuteQWaylandKeymap, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandKeymap(
    QWaylandKeymap *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandKeymap *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandKeymap, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandKeymap() {
  return &QWaylandKeymap::staticMetaObject;
}

//  a QQmlListProperty<QObject> a ritual of QWaylandKeymap gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandKeymap__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

#if QT_CONFIG(wayland_compositor_quick)
//  reads the data member QList<QObject *> QWaylandKeymap::m_children
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_14QWaylandKeymap10m_children(
    QWaylandKeymap *self) {
  return &self->m_children;
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  writes the data member QList<QObject *> QWaylandKeymap::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_14QWaylandKeymap10m_children(
    QWaylandKeymap *self,
    const QList<QObject *> *value) {
  self->m_children = *value;
}
#endif  // QT_CONFIG(wayland_compositor_quick)
