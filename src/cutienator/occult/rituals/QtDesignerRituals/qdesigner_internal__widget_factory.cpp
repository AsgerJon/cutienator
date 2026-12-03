//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/widgetfactory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/widgetfactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A qdesigner_internal::WidgetFactory that Python can take functions over in. Every qdesigner_internal::WidgetFactory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*Cuteqdesigner_internal_WidgetFactoryCall0)(const void *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_WidgetFactoryCall1)(const void *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_WidgetFactoryCall2)(const void *, const QString *, QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_WidgetFactoryCall3)(const void *, QWidget *, QLayout *, int, int *);
typedef bool (*Cuteqdesigner_internal_WidgetFactoryCall4)(const void *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_WidgetFactoryCall5)(const void *, QObject *, int *);
typedef void * (*Cuteqdesigner_internal_WidgetFactoryCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_WidgetFactoryCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_WidgetFactoryCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_WidgetFactoryCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_WidgetFactoryCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_WidgetFactoryCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_WidgetFactoryCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_WidgetFactoryCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_WidgetFactory : public qdesigner_internal::WidgetFactory {
public:
  using qdesigner_internal::WidgetFactory::WidgetFactory;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK31QDesignerWidgetFactoryInterface17containerOfWidgetEP7QWidget")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerWidgetFactoryInterface17widgetOfContainerEP7QWidget")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerWidgetFactoryInterface12createWidgetERK7QStringP7QWidget")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerWidgetFactoryInterface12createLayoutEP7QWidgetP7QLayouti")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN31QDesignerWidgetFactoryInterface19isPassiveInteractorEP7QWidget")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerWidgetFactoryInterface10initializeEP7QObject")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK31QDesignerWidgetFactoryInterface4coreEv")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QWidget *qdesigner_internal::WidgetFactory::containerOfWidget(QWidget
  //      *widget) const
  QWidget *containerOfWidget(QWidget *widget) const override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall0 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall0>(taken[0]);
      void * given = call(this, widget, &handled);
      if (handled) return static_cast<QWidget *>(given);
    }
    return qdesigner_internal::WidgetFactory::containerOfWidget(widget);
  }

  //  QWidget *qdesigner_internal::WidgetFactory::widgetOfContainer(QWidget
  //      *widget) const
  QWidget *widgetOfContainer(QWidget *widget) const override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall1 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall1>(taken[1]);
      void * given = call(this, widget, &handled);
      if (handled) return static_cast<QWidget *>(given);
    }
    return qdesigner_internal::WidgetFactory::widgetOfContainer(widget);
  }

  //  QWidget *qdesigner_internal::WidgetFactory::createWidget(const
  //      QString &className, QWidget *parentWidget) const
  QWidget *createWidget(
      const QString &className,
      QWidget *parentWidget) const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall2 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall2>(taken[2]);
      void * given = call(this, &className, parentWidget, &handled);
      if (handled) return static_cast<QWidget *>(given);
    }
    return qdesigner_internal::WidgetFactory::createWidget(className, parentWidget);
  }

  //  QLayout *qdesigner_internal::WidgetFactory::createLayout(QWidget
  //      *widget, QLayout *layout, int type) const
  QLayout *createLayout(
      QWidget *widget,
      QLayout *layout,
      int type) const override {
    if (taken[3]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall3 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall3>(taken[3]);
      void * given = call(this, widget, layout, type, &handled);
      if (handled) return static_cast<QLayout *>(given);
    }
    return qdesigner_internal::WidgetFactory::createLayout(widget, layout, type);
  }

  //  bool qdesigner_internal::WidgetFactory::isPassiveInteractor(QWidget
  //      *widget)
  bool isPassiveInteractor(QWidget *widget) override {
    if (taken[4]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall4 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall4>(taken[4]);
      bool given = call(this, widget, &handled);
      if (handled) return given;
    }
    return qdesigner_internal::WidgetFactory::isPassiveInteractor(widget);
  }

  //  void qdesigner_internal::WidgetFactory::initialize(QObject *object)
  //      const
  void initialize(QObject *object) const override {
    if (taken[5]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall5 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall5>(taken[5]);
      call(this, object, &handled);
      if (handled) return;
    }
    qdesigner_internal::WidgetFactory::initialize(object);
  }

  //  QDesignerFormEditorInterface
  //      *qdesigner_internal::WidgetFactory::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[6]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall6 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QDesignerFormEditorInterface *>(given);
    }
    return qdesigner_internal::WidgetFactory::core();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall7 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall7>(taken[7]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall8 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall8>(taken[8]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall9 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall10 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall11 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall12 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall12>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      Cuteqdesigner_internal_WidgetFactoryCall13 call = reinterpret_cast<Cuteqdesigner_internal_WidgetFactoryCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::WidgetFactory::metaObject();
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
    return qdesigner_internal::WidgetFactory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::WidgetFactory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal13WidgetFactory10metaObjectEv(
    const qdesigner_internal::WidgetFactory *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::WidgetFactory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal13WidgetFactory11qt_metacastEPKc(
    qdesigner_internal::WidgetFactory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::WidgetFactory::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal13WidgetFactory11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::WidgetFactory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::WidgetFactory::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal13WidgetFactory2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::WidgetFactory::tr(s, c, n));
}

//  qdesigner_internal::WidgetFactory::WidgetFactory(QDesignerFormEditorInter
//      face *core, QObject *parent)
extern "C" Q_DECL_EXPORT
qdesigner_internal::WidgetFactory *ritual_ZN18qdesigner_internal13WidgetFactoryC1EP28QDesignerFormEditorInterfaceP7QObject(
    QDesignerFormEditorInterface *core,
    QObject *parent) {
  return new Cuteqdesigner_internal_WidgetFactory(core, parent);
}

//  qdesigner_internal::WidgetFactory::~WidgetFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactoryD1Ev(
    qdesigner_internal::WidgetFactory *self) {
  delete self;
}

//  QWidget *qdesigner_internal::WidgetFactory::containerOfWidget(QWidget
//      *widget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal13WidgetFactory17containerOfWidgetEP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *widget) {
  return self->containerOfWidget(widget);
}

//  QWidget *qdesigner_internal::WidgetFactory::widgetOfContainer(QWidget
//      *widget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal13WidgetFactory17widgetOfContainerEP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *widget) {
  return self->widgetOfContainer(widget);
}

//  QObject *qdesigner_internal::WidgetFactory::createObject(const QString
//      &className, QObject *parent) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK18qdesigner_internal13WidgetFactory12createObjectERK7QStringP7QObject(
    const qdesigner_internal::WidgetFactory *self,
    const QString *className,
    QObject *parent) {
  return self->createObject(*className, parent);
}

//  QWidget *qdesigner_internal::WidgetFactory::createWidget(const QString
//      &className, QWidget *parentWidget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal13WidgetFactory12createWidgetERK7QStringP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    const QString *className,
    QWidget *parentWidget) {
  return self->createWidget(*className, parentWidget);
}

//  QLayout *qdesigner_internal::WidgetFactory::createLayout(QWidget *widget,
//      QLayout *layout, int type) const
extern "C" Q_DECL_EXPORT
QLayout *ritual_ZNK18qdesigner_internal13WidgetFactory12createLayoutEP7QWidgetP7QLayouti(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *widget,
    QLayout *layout,
    int type) {
  return self->createLayout(widget, layout, type);
}

//  bool qdesigner_internal::WidgetFactory::isPassiveInteractor(QWidget
//      *widget)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal13WidgetFactory19isPassiveInteractorEP7QWidget(
    qdesigner_internal::WidgetFactory *self,
    QWidget *widget) {
  return self->isPassiveInteractor(widget);
}

//  void qdesigner_internal::WidgetFactory::initialize(QObject *object) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal13WidgetFactory10initializeEP7QObject(
    const qdesigner_internal::WidgetFactory *self,
    QObject *object) {
  self->initialize(object);
}

//  void qdesigner_internal::WidgetFactory::initializeCommon(QWidget *object)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal13WidgetFactory16initializeCommonEP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *object) {
  self->initializeCommon(object);
}

//  void qdesigner_internal::WidgetFactory::initializePreview(QWidget
//      *object) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal13WidgetFactory17initializePreviewEP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *object) {
  self->initializePreview(object);
}

//  QDesignerFormEditorInterface *qdesigner_internal::WidgetFactory::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK18qdesigner_internal13WidgetFactory4coreEv(
    const qdesigner_internal::WidgetFactory *self) {
  return self->core();
}

//  QString qdesigner_internal::WidgetFactory::classNameOf(QDesignerFormEdito
//      rInterface *core, const QObject *o)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal13WidgetFactory11classNameOfEP28QDesignerFormEditorInterfacePK7QObject(
    QDesignerFormEditorInterface *core,
    const QObject *o) {
  return new QString(
      qdesigner_internal::WidgetFactory::classNameOf(
          core,
          o));
}

//  QDesignerFormWindowInterface *qdesigner_internal::WidgetFactory::currentF
//      ormWindow(QDesignerFormWindowInterface *fw)
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZN18qdesigner_internal13WidgetFactory17currentFormWindowEP28QDesignerFormWindowInterface(
    qdesigner_internal::WidgetFactory *self,
    QDesignerFormWindowInterface *fw) {
  return self->currentFormWindow(fw);
}

//  QLayout *qdesigner_internal::WidgetFactory::createUnmanagedLayout(QWidget
//      *parentWidget, int type)
extern "C" Q_DECL_EXPORT
QLayout *ritual_ZN18qdesigner_internal13WidgetFactory21createUnmanagedLayoutEP7QWidgeti(
    QWidget *parentWidget,
    int type) {
  return qdesigner_internal::WidgetFactory::createUnmanagedLayout(
      parentWidget,
      type);
}

//  QString qdesigner_internal::WidgetFactory::styleName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal13WidgetFactory9styleNameEv(
    const qdesigner_internal::WidgetFactory *self) {
  return new QString(self->styleName());
}

//  void qdesigner_internal::WidgetFactory::setStyleName(const QString
//      &styleName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactory12setStyleNameERK7QString(
    qdesigner_internal::WidgetFactory *self,
    const QString *styleName) {
  self->setStyleName(*styleName);
}

//  QStyle *qdesigner_internal::WidgetFactory::getStyle(const QString
//      &styleName)
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZN18qdesigner_internal13WidgetFactory8getStyleERK7QString(
    qdesigner_internal::WidgetFactory *self,
    const QString *styleName) {
  return self->getStyle(*styleName);
}

//  QStyle *qdesigner_internal::WidgetFactory::style() const
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZNK18qdesigner_internal13WidgetFactory5styleEv(
    const qdesigner_internal::WidgetFactory *self) {
  return self->style();
}

//  void qdesigner_internal::WidgetFactory::applyStyleTopLevel(const QString
//      &styleName, QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactory18applyStyleTopLevelERK7QStringP7QWidget(
    qdesigner_internal::WidgetFactory *self,
    const QString *styleName,
    QWidget *w) {
  self->applyStyleTopLevel(*styleName, w);
}

//  void qdesigner_internal::WidgetFactory::applyStyleToTopLevel(QStyle
//      *style, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactory20applyStyleToTopLevelEP6QStyleP7QWidget(
    QStyle *style,
    QWidget *widget) {
  qdesigner_internal::WidgetFactory::applyStyleToTopLevel(style, widget);
}

//  bool qdesigner_internal::WidgetFactory::isFormEditorObject(const QObject
//      *o)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal13WidgetFactory18isFormEditorObjectEPK7QObject(
    const QObject *o) {
  return qdesigner_internal::WidgetFactory::isFormEditorObject(o);
}

//  void qdesigner_internal::WidgetFactory::loadPlugins()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactory11loadPluginsEv(
    qdesigner_internal::WidgetFactory *self) {
  self->loadPlugins();
}

//  void qdesigner_internal::WidgetFactory::activeFormWindowChanged(QDesigner
//      FormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactory23activeFormWindowChangedEP28QDesignerFormWindowInterface(
    qdesigner_internal::WidgetFactory *self,
    QDesignerFormWindowInterface *formWindow) {
  self->activeFormWindowChanged(formWindow);
}

//  void qdesigner_internal::WidgetFactory::formWindowAdded(QDesignerFormWind
//      owInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactory15formWindowAddedEP28QDesignerFormWindowInterface(
    qdesigner_internal::WidgetFactory *self,
    QDesignerFormWindowInterface *formWindow) {
  self->formWindowAdded(formWindow);
}

//  QWidget *qdesigner_internal::WidgetFactory::createCustomWidget(const
//      QString &className, QWidget *parentWidget, bool *creationError) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal13WidgetFactory18createCustomWidgetERK7QStringP7QWidgetPb(
    const qdesigner_internal::WidgetFactory *self,
    const QString *className,
    QWidget *parentWidget,
    bool *creationError) {
  return self->createCustomWidget(*className, parentWidget, creationError);
}

//  void qdesigner_internal::WidgetFactory::setFormWindowStyle(QDesignerFormW
//      indowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal13WidgetFactory18setFormWindowStyleEP28QDesignerFormWindowInterface(
    qdesigner_internal::WidgetFactory *self,
    QDesignerFormWindowInterface *formWindow) {
  self->setFormWindowStyle(formWindow);
}

//  a Python function taken by a Cuteqdesigner_internal_WidgetFactory, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_WidgetFactory(
    qdesigner_internal::WidgetFactory *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_WidgetFactory *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::WidgetFactory, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_WidgetFactory() {
  return &qdesigner_internal::WidgetFactory::staticMetaObject;
}

//  QWidget *qdesigner_internal::WidgetFactory::containerOfWidget(QWidget
//      *widget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZNK18qdesigner_internal13WidgetFactory17containerOfWidgetEP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *widget) {
  return self->qdesigner_internal::WidgetFactory::containerOfWidget(widget);
}

//  QWidget *qdesigner_internal::WidgetFactory::widgetOfContainer(QWidget
//      *widget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZNK18qdesigner_internal13WidgetFactory17widgetOfContainerEP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *widget) {
  return self->qdesigner_internal::WidgetFactory::widgetOfContainer(widget);
}

//  QWidget *qdesigner_internal::WidgetFactory::createWidget(const QString
//      &className, QWidget *parentWidget) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZNK18qdesigner_internal13WidgetFactory12createWidgetERK7QStringP7QWidget(
    const qdesigner_internal::WidgetFactory *self,
    const QString *className,
    QWidget *parentWidget) {
  return self->qdesigner_internal::WidgetFactory::createWidget(
      *className,
      parentWidget);
}

//  QLayout *qdesigner_internal::WidgetFactory::createLayout(QWidget *widget,
//      QLayout *layout, int type) const
extern "C" Q_DECL_EXPORT
QLayout *ritual_own_ZNK18qdesigner_internal13WidgetFactory12createLayoutEP7QWidgetP7QLayouti(
    const qdesigner_internal::WidgetFactory *self,
    QWidget *widget,
    QLayout *layout,
    int type) {
  return self->qdesigner_internal::WidgetFactory::createLayout(
      widget,
      layout,
      type);
}

//  bool qdesigner_internal::WidgetFactory::isPassiveInteractor(QWidget
//      *widget)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18qdesigner_internal13WidgetFactory19isPassiveInteractorEP7QWidget(
    qdesigner_internal::WidgetFactory *self,
    QWidget *widget) {
  return self->qdesigner_internal::WidgetFactory::isPassiveInteractor(
      widget);
}

//  void qdesigner_internal::WidgetFactory::initialize(QObject *object) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18qdesigner_internal13WidgetFactory10initializeEP7QObject(
    const qdesigner_internal::WidgetFactory *self,
    QObject *object) {
  self->qdesigner_internal::WidgetFactory::initialize(object);
}

//  QDesignerFormEditorInterface *qdesigner_internal::WidgetFactory::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_own_ZNK18qdesigner_internal13WidgetFactory4coreEv(
    const qdesigner_internal::WidgetFactory *self) {
  return self->qdesigner_internal::WidgetFactory::core();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtUiPlugin/customwidget.h>
#include <QtWidgets/qstyle.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QDesignerFormEditorInterface *
//      qdesigner_internal::WidgetFactory::m_core
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_get_18qdesigner_internal13WidgetFactory6m_core(
    qdesigner_internal::WidgetFactory *self) {
  return self->m_core;
}

//  writes the data member QDesignerFormEditorInterface *
//      qdesigner_internal::WidgetFactory::m_core
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13WidgetFactory6m_core(
    qdesigner_internal::WidgetFactory *self,
    QDesignerFormEditorInterface *value) {
  self->m_core = value;
}

//  reads the data member QMap<QString, QDesignerCustomWidgetInterface *>
//      qdesigner_internal::WidgetFactory::m_customFactory
extern "C" Q_DECL_EXPORT
QMap<QString, QDesignerCustomWidgetInterface *> *ritual_get_18qdesigner_internal13WidgetFactory15m_customFactory(
    qdesigner_internal::WidgetFactory *self) {
  return &self->m_customFactory;
}

//  writes the data member QMap<QString, QDesignerCustomWidgetInterface *>
//      qdesigner_internal::WidgetFactory::m_customFactory
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13WidgetFactory15m_customFactory(
    qdesigner_internal::WidgetFactory *self,
    const QMap<QString, QDesignerCustomWidgetInterface *> *value) {
  self->m_customFactory = *value;
}

//  reads the data member QDesignerFormWindowInterface *
//      qdesigner_internal::WidgetFactory::m_formWindow
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_get_18qdesigner_internal13WidgetFactory12m_formWindow(
    qdesigner_internal::WidgetFactory *self) {
  return self->m_formWindow;
}

//  writes the data member QDesignerFormWindowInterface *
//      qdesigner_internal::WidgetFactory::m_formWindow
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13WidgetFactory12m_formWindow(
    qdesigner_internal::WidgetFactory *self,
    QDesignerFormWindowInterface *value) {
  self->m_formWindow = value;
}

//  reads the data member QStyle *
//      qdesigner_internal::WidgetFactory::m_currentStyle
extern "C" Q_DECL_EXPORT
QStyle *ritual_get_18qdesigner_internal13WidgetFactory14m_currentStyle(
    qdesigner_internal::WidgetFactory *self) {
  return self->m_currentStyle;
}

//  writes the data member QStyle *
//      qdesigner_internal::WidgetFactory::m_currentStyle
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13WidgetFactory14m_currentStyle(
    qdesigner_internal::WidgetFactory *self,
    QStyle *value) {
  self->m_currentStyle = value;
}

//  reads the data member QHash<QString, QStyle *>
//      qdesigner_internal::WidgetFactory::m_styleCache
extern "C" Q_DECL_EXPORT
QHash<QString, QStyle *> *ritual_get_18qdesigner_internal13WidgetFactory12m_styleCache(
    qdesigner_internal::WidgetFactory *self) {
  return &self->m_styleCache;
}

//  writes the data member QHash<QString, QStyle *>
//      qdesigner_internal::WidgetFactory::m_styleCache
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal13WidgetFactory12m_styleCache(
    qdesigner_internal::WidgetFactory *self,
    const QHash<QString, QStyle *> *value) {
  self->m_styleCache = *value;
}
