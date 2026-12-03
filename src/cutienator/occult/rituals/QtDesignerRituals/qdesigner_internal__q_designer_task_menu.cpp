//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_taskmenu_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_taskmenu_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(action)
#include <QtGui/qaction.h>
#endif
#include <QtCore/qobject.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A qdesigner_internal::QDesignerTaskMenu that Python can take functions over in. Every qdesigner_internal::QDesignerTaskMenu
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QAction *> * (*Cuteqdesigner_internal_QDesignerTaskMenuCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerTaskMenuCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerTaskMenuCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerTaskMenuCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerTaskMenuCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerTaskMenuCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerTaskMenuCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerTaskMenuCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void * (*Cuteqdesigner_internal_QDesignerTaskMenuCall8)(const void *, int *);
class Cuteqdesigner_internal_QDesignerTaskMenu : public qdesigner_internal::QDesignerTaskMenu {
public:
  using qdesigner_internal::QDesignerTaskMenu::QDesignerTaskMenu;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK26QDesignerTaskMenuExtension11taskActionsEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK26QDesignerTaskMenuExtension19preferredEditActionEv")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  QList<QAction *> qdesigner_internal::QDesignerTaskMenu::taskActions()
  //      const
  QList<QAction *> taskActions() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall0>(taken[0]);
      const QList<QAction *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::QDesignerTaskMenu::taskActions();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QAction *QDesignerTaskMenuExtension::preferredEditAction() const
  QAction *preferredEditAction() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerTaskMenuCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerTaskMenuCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAction *>(cuteGiven);
    }
    return QDesignerTaskMenuExtension::preferredEditAction();
  }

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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::QDesignerTaskMenu::metaObject();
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
    return qdesigner_internal::QDesignerTaskMenu::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::QDesignerTaskMenu::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal17QDesignerTaskMenu10metaObjectEv(
    const qdesigner_internal::QDesignerTaskMenu *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::QDesignerTaskMenu::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal17QDesignerTaskMenu11qt_metacastEPKc(
    qdesigner_internal::QDesignerTaskMenu *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::QDesignerTaskMenu::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal17QDesignerTaskMenu11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::QDesignerTaskMenu *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::QDesignerTaskMenu::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal17QDesignerTaskMenu2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::QDesignerTaskMenu::tr(s, c, n));
}

//  qdesigner_internal::QDesignerTaskMenu::QDesignerTaskMenu(QWidget *widget,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerTaskMenu *ritual_ZN18qdesigner_internal17QDesignerTaskMenuC1EP7QWidgetP7QObject(
    QWidget *widget,
    QObject *parent) {
  return new Cuteqdesigner_internal_QDesignerTaskMenu(widget, parent);
}

//  qdesigner_internal::QDesignerTaskMenu::~QDesignerTaskMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenuD1Ev(
    qdesigner_internal::QDesignerTaskMenu *self) {
  delete self;
}

//  QWidget *qdesigner_internal::QDesignerTaskMenu::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal17QDesignerTaskMenu6widgetEv(
    const qdesigner_internal::QDesignerTaskMenu *self) {
  return self->widget();
}

//  QList<QAction *> qdesigner_internal::QDesignerTaskMenu::taskActions()
//      const
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_ZNK18qdesigner_internal17QDesignerTaskMenu11taskActionsEv(
    const qdesigner_internal::QDesignerTaskMenu *self) {
  return new QList<QAction *>(self->taskActions());
}

//  bool qdesigner_internal::QDesignerTaskMenu::isSlotNavigationEnabled(const
//      QDesignerFormEditorInterface *core)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal17QDesignerTaskMenu23isSlotNavigationEnabledEPK28QDesignerFormEditorInterface(
    const QDesignerFormEditorInterface *core) {
  return qdesigner_internal::QDesignerTaskMenu::isSlotNavigationEnabled(
      core);
}

//  void qdesigner_internal::QDesignerTaskMenu::navigateToSlot(QDesignerFormE
//      ditorInterface *core, QObject *o, const QString &defaultSignal)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu14navigateToSlotEP28QDesignerFormEditorInterfaceP7QObjectRK7QString(
    QDesignerFormEditorInterface *core,
    QObject *o,
    const QString *defaultSignal) {
  qdesigner_internal::QDesignerTaskMenu::navigateToSlot(
      core,
      o,
      *defaultSignal);
}

//  QDesignerFormWindowInterface
//      *qdesigner_internal::QDesignerTaskMenu::formWindow() const
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZNK18qdesigner_internal17QDesignerTaskMenu10formWindowEv(
    const qdesigner_internal::QDesignerTaskMenu *self) {
  return self->formWindow();
}

//  void qdesigner_internal::QDesignerTaskMenu::changeTextProperty(const
//      QString &propertyName, const QString &windowTitle, PropertyMode pm,
//      Qt::TextFormat desiredFormat)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu18changeTextPropertyERK7QStringS3_NS0_12PropertyModeEN2Qt10TextFormatE(
    qdesigner_internal::QDesignerTaskMenu *self,
    const QString *propertyName,
    const QString *windowTitle,
    qdesigner_internal::QDesignerTaskMenu::PropertyMode pm,
    Qt::TextFormat desiredFormat) {
  self->changeTextProperty(*propertyName, *windowTitle, pm, desiredFormat);
}

//  QAction *qdesigner_internal::QDesignerTaskMenu::createSeparator()
extern "C" Q_DECL_EXPORT
QAction *ritual_ZN18qdesigner_internal17QDesignerTaskMenu15createSeparatorEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  return self->createSeparator();
}

//  QObjectList
//      qdesigner_internal::QDesignerTaskMenu::applicableObjects(const
//      QDesignerFormWindowInterface *fw, PropertyMode pm) const
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_ZNK18qdesigner_internal17QDesignerTaskMenu17applicableObjectsEPK28QDesignerFormWindowInterfaceNS0_12PropertyModeE(
    const qdesigner_internal::QDesignerTaskMenu *self,
    const QDesignerFormWindowInterface *fw,
    qdesigner_internal::QDesignerTaskMenu::PropertyMode pm) {
  return new QList<QObject *>(self->applicableObjects(fw, pm));
}

//  QWidgetList
//      qdesigner_internal::QDesignerTaskMenu::applicableWidgets(const
//      QDesignerFormWindowInterface *fw, PropertyMode pm) const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal17QDesignerTaskMenu17applicableWidgetsEPK28QDesignerFormWindowInterfaceNS0_12PropertyModeE(
    const qdesigner_internal::QDesignerTaskMenu *self,
    const QDesignerFormWindowInterface *fw,
    qdesigner_internal::QDesignerTaskMenu::PropertyMode pm) {
  return new QList<QWidget *>(self->applicableWidgets(fw, pm));
}

//  void qdesigner_internal::QDesignerTaskMenu::setProperty(QDesignerFormWind
//      owInterface *fw, PropertyMode pm, const QString &name, const QVariant
//      &newValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu11setPropertyEP28QDesignerFormWindowInterfaceNS0_12PropertyModeERK7QStringRK8QVariant(
    qdesigner_internal::QDesignerTaskMenu *self,
    QDesignerFormWindowInterface *fw,
    qdesigner_internal::QDesignerTaskMenu::PropertyMode pm,
    const QString *name,
    const QVariant *newValue) {
  self->setProperty(fw, pm, *name, *newValue);
}

//  void qdesigner_internal::QDesignerTaskMenu::changeObjectName()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu16changeObjectNameEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->changeObjectName();
}

//  void qdesigner_internal::QDesignerTaskMenu::changeToolTip()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu13changeToolTipEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->changeToolTip();
}

//  void qdesigner_internal::QDesignerTaskMenu::changeWhatsThis()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu15changeWhatsThisEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->changeWhatsThis();
}

//  void qdesigner_internal::QDesignerTaskMenu::changeStyleSheet()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu16changeStyleSheetEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->changeStyleSheet();
}

//  void qdesigner_internal::QDesignerTaskMenu::createMenuBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu13createMenuBarEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->createMenuBar();
}

//  void qdesigner_internal::QDesignerTaskMenu::addToolBar(Qt::ToolBarArea
//      area)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu10addToolBarEN2Qt11ToolBarAreaE(
    qdesigner_internal::QDesignerTaskMenu *self,
    Qt::ToolBarArea area) {
  self->addToolBar(area);
}

//  void qdesigner_internal::QDesignerTaskMenu::createStatusBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu15createStatusBarEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->createStatusBar();
}

//  void qdesigner_internal::QDesignerTaskMenu::removeStatusBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu15removeStatusBarEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->removeStatusBar();
}

//  void qdesigner_internal::QDesignerTaskMenu::containerFakeMethods()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu20containerFakeMethodsEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->containerFakeMethods();
}

//  void qdesigner_internal::QDesignerTaskMenu::slotNavigateToSlot()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu18slotNavigateToSlotEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->slotNavigateToSlot();
}

//  void qdesigner_internal::QDesignerTaskMenu::applySize(QAction *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu9applySizeEP7QAction(
    qdesigner_internal::QDesignerTaskMenu *self,
    QAction *a) {
  self->applySize(a);
}

//  void qdesigner_internal::QDesignerTaskMenu::slotLayoutAlignment()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerTaskMenu19slotLayoutAlignmentEv(
    qdesigner_internal::QDesignerTaskMenu *self) {
  self->slotLayoutAlignment();
}

//  qdesigner_internal::QDesignerTaskMenu as the QDesignerTaskMenuExtension
//      it is built on
extern "C" Q_DECL_EXPORT
QDesignerTaskMenuExtension *ritual_cast_qdesigner_internal_QDesignerTaskMenu_QDesignerTaskMenuExtension(
    qdesigner_internal::QDesignerTaskMenu *self) {
  return static_cast<QDesignerTaskMenuExtension *>(self);
}

//  a Python function taken by a Cuteqdesigner_internal_QDesignerTaskMenu,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_QDesignerTaskMenu(
    qdesigner_internal::QDesignerTaskMenu *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_QDesignerTaskMenu *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::QDesignerTaskMenu, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_QDesignerTaskMenu() {
  return &qdesigner_internal::QDesignerTaskMenu::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QAction *> qdesigner_internal::QDesignerTaskMenu::taskActions()
//      const
extern "C" Q_DECL_EXPORT
QList<QAction *> *ritual_own_ZNK18qdesigner_internal17QDesignerTaskMenu11taskActionsEv(
    const qdesigner_internal::QDesignerTaskMenu *self) {
  return new QList<QAction *>(
      self->qdesigner_internal::QDesignerTaskMenu::taskActions());
}
