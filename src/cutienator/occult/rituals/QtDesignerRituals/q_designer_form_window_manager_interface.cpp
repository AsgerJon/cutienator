//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/abstractformwindowmanager.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtDesigner/abstractformwindowmanager.h>
#include <QtCore/qstring.h>
#include <QtDesigner/abstractdnditem.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QDesignerFormWindowManagerInterface that Python can take functions over in. Every QDesignerFormWindowManagerInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQDesignerFormWindowManagerInterfaceCall0)(const void *, int, int *);
typedef void * (*CuteQDesignerFormWindowManagerInterfaceCall1)(const void *, int, int *);
typedef void * (*CuteQDesignerFormWindowManagerInterfaceCall2)(const void *, int *);
typedef int (*CuteQDesignerFormWindowManagerInterfaceCall3)(const void *, int *);
typedef void * (*CuteQDesignerFormWindowManagerInterfaceCall4)(const void *, int, int *);
typedef void * (*CuteQDesignerFormWindowManagerInterfaceCall5)(const void *, QWidget *, int, int *);
typedef void * (*CuteQDesignerFormWindowManagerInterfaceCall6)(const void *, int *);
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall7)(const void *, const QList<QDesignerDnDItemInterface *> *, int *);
typedef const QPixmap * (*CuteQDesignerFormWindowManagerInterfaceCall8)(const void *, int *);
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall9)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall10)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall11)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall12)(const void *, int *);
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall13)(const void *, int *);
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall14)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerFormWindowManagerInterfaceCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerFormWindowManagerInterfaceCall16)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall17)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall18)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerFormWindowManagerInterfaceCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerFormWindowManagerInterface : public QDesignerFormWindowManagerInterface {
public:
  using QDesignerFormWindowManagerInterface::QDesignerFormWindowManagerInterface;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface6actionENS_6ActionE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface11actionGroupENS_11ActionGroupE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface16activeFormWindowEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface15formWindowCountEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface10formWindowEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16createFormWindowEP7QWidget6QFlagsIN2Qt10WindowTypeEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface4coreEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface9dragItemsERK5QListIP25QDesignerDnDItemInterfaceE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface19createPreviewPixmapEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface13addFormWindowEP28QDesignerFormWindowInterface")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16removeFormWindowEP28QDesignerFormWindowInterface")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface19setActiveFormWindowEP28QDesignerFormWindowInterface")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface11showPreviewEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16closeAllPreviewsEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16showPluginDialogEv")) {
      taken[14] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QAction *QDesignerFormWindowManagerInterface::action(Action action)
  //      const
  QAction *action(
      QDesignerFormWindowManagerInterface::Action action) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, static_cast<int>(action), &cuteHandled);
      if (cuteHandled) return static_cast<QAction *>(cuteGiven);
    }
    return nullptr;
  }

  //  QActionGroup
  //      *QDesignerFormWindowManagerInterface::actionGroup(ActionGroup
  //      actionGroup) const
  QActionGroup *actionGroup(
      QDesignerFormWindowManagerInterface::ActionGroup actionGroup) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, static_cast<int>(actionGroup), &cuteHandled);
      if (cuteHandled) return static_cast<QActionGroup *>(cuteGiven);
    }
    return nullptr;
  }

  //  QDesignerFormWindowInterface
  //      *QDesignerFormWindowManagerInterface::activeFormWindow() const
  QDesignerFormWindowInterface *activeFormWindow() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormWindowInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  int QDesignerFormWindowManagerInterface::formWindowCount() const
  int formWindowCount() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  QDesignerFormWindowInterface
  //      *QDesignerFormWindowManagerInterface::formWindow(int index) const
  QDesignerFormWindowInterface *formWindow(int index) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormWindowInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  QDesignerFormWindowInterface
  //      *QDesignerFormWindowManagerInterface::createFormWindow(QWidget
  //      *parentWidget, Qt::WindowFlags flags)
  QDesignerFormWindowInterface *createFormWindow(
      QWidget *parentWidget,
      Qt::WindowFlags flags) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, parentWidget, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormWindowInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  QDesignerFormEditorInterface
  //      *QDesignerFormWindowManagerInterface::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  void QDesignerFormWindowManagerInterface::dragItems(const
  //      QList<QDesignerDnDItemInterface *> &item_list)
  void dragItems(
      const QList<QDesignerDnDItemInterface *> &item_list) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall7>(taken[7]);
      cuteCall(this, &item_list, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QPixmap QDesignerFormWindowManagerInterface::createPreviewPixmap()
  //      const
  QPixmap createPreviewPixmap() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall8>(taken[8]);
      const QPixmap * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPixmap();
  }

  //  void QDesignerFormWindowManagerInterface::addFormWindow(QDesignerForm
  //      WindowInterface *formWindow)
  void addFormWindow(QDesignerFormWindowInterface *formWindow) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall9 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall9>(taken[9]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::removeFormWindow(QDesignerF
  //      ormWindowInterface *formWindow)
  void removeFormWindow(QDesignerFormWindowInterface *formWindow) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall10 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall10>(taken[10]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::setActiveFormWindow(QDesign
  //      erFormWindowInterface *formWindow)
  void setActiveFormWindow(
      QDesignerFormWindowInterface *formWindow) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall11 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall11>(taken[11]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::showPreview()
  void showPreview() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall12 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::closeAllPreviews()
  void closeAllPreviews() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall13 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::showPluginDialog()
  void showPluginDialog() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall14 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall14>(taken[14]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall15 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall16 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall17 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall18 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall19 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall20 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall20>(taken[20]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDesignerFormWindowManagerInterfaceCall21 cuteCall = reinterpret_cast<CuteQDesignerFormWindowManagerInterfaceCall21>(taken[21]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QDesignerFormWindowManagerInterface::metaObject();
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
    return QDesignerFormWindowManagerInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerFormWindowManagerInterface::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK35QDesignerFormWindowManagerInterface10metaObjectEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->metaObject();
}

//  void *QDesignerFormWindowManagerInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN35QDesignerFormWindowManagerInterface11qt_metacastEPKc(
    QDesignerFormWindowManagerInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerFormWindowManagerInterface::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN35QDesignerFormWindowManagerInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerFormWindowManagerInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerFormWindowManagerInterface::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN35QDesignerFormWindowManagerInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerFormWindowManagerInterface::tr(s, c, n));
}

//  QDesignerFormWindowManagerInterface::~QDesignerFormWindowManagerInterface
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterfaceD1Ev(
    QDesignerFormWindowManagerInterface *self) {
  delete self;
}

//  QAction *QDesignerFormWindowManagerInterface::action(Action action) const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface6actionENS_6ActionE(
    const QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowManagerInterface::Action action) {
  return self->action(action);
}

//  QActionGroup
//      *QDesignerFormWindowManagerInterface::actionGroup(ActionGroup
//      actionGroup) const
extern "C" Q_DECL_EXPORT
QActionGroup *ritual_ZNK35QDesignerFormWindowManagerInterface11actionGroupENS_11ActionGroupE(
    const QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowManagerInterface::ActionGroup actionGroup) {
  return self->actionGroup(actionGroup);
}

#if QT_CONFIG(clipboard)
//  QAction *QDesignerFormWindowManagerInterface::actionCut() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface9actionCutEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionCut();
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  QAction *QDesignerFormWindowManagerInterface::actionCopy() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface10actionCopyEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionCopy();
}
#endif  // QT_CONFIG(clipboard)

#if QT_CONFIG(clipboard)
//  QAction *QDesignerFormWindowManagerInterface::actionPaste() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface11actionPasteEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionPaste();
}
#endif  // QT_CONFIG(clipboard)

//  QAction *QDesignerFormWindowManagerInterface::actionDelete() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface12actionDeleteEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionDelete();
}

//  QAction *QDesignerFormWindowManagerInterface::actionSelectAll() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface15actionSelectAllEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionSelectAll();
}

//  QAction *QDesignerFormWindowManagerInterface::actionLower() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface11actionLowerEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionLower();
}

//  QAction *QDesignerFormWindowManagerInterface::actionRaise() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface11actionRaiseEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionRaise();
}

//  QAction *QDesignerFormWindowManagerInterface::actionUndo() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface10actionUndoEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionUndo();
}

//  QAction *QDesignerFormWindowManagerInterface::actionRedo() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface10actionRedoEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionRedo();
}

//  QAction *QDesignerFormWindowManagerInterface::actionHorizontalLayout()
//      const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface22actionHorizontalLayoutEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionHorizontalLayout();
}

//  QAction *QDesignerFormWindowManagerInterface::actionVerticalLayout()
//      const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface20actionVerticalLayoutEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionVerticalLayout();
}

//  QAction *QDesignerFormWindowManagerInterface::actionSplitHorizontal()
//      const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface21actionSplitHorizontalEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionSplitHorizontal();
}

//  QAction *QDesignerFormWindowManagerInterface::actionSplitVertical() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface19actionSplitVerticalEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionSplitVertical();
}

//  QAction *QDesignerFormWindowManagerInterface::actionGridLayout() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface16actionGridLayoutEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionGridLayout();
}

//  QAction *QDesignerFormWindowManagerInterface::actionFormLayout() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface16actionFormLayoutEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionFormLayout();
}

//  QAction *QDesignerFormWindowManagerInterface::actionBreakLayout() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface17actionBreakLayoutEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionBreakLayout();
}

//  QAction *QDesignerFormWindowManagerInterface::actionAdjustSize() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface16actionAdjustSizeEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionAdjustSize();
}

//  QAction *QDesignerFormWindowManagerInterface::actionSimplifyLayout()
//      const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK35QDesignerFormWindowManagerInterface20actionSimplifyLayoutEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->actionSimplifyLayout();
}

//  QDesignerFormWindowInterface
//      *QDesignerFormWindowManagerInterface::activeFormWindow() const
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZNK35QDesignerFormWindowManagerInterface16activeFormWindowEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->activeFormWindow();
}

//  int QDesignerFormWindowManagerInterface::formWindowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK35QDesignerFormWindowManagerInterface15formWindowCountEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->formWindowCount();
}

//  QDesignerFormWindowInterface
//      *QDesignerFormWindowManagerInterface::formWindow(int index) const
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZNK35QDesignerFormWindowManagerInterface10formWindowEi(
    const QDesignerFormWindowManagerInterface *self,
    int index) {
  return self->formWindow(index);
}

//  QDesignerFormWindowInterface
//      *QDesignerFormWindowManagerInterface::createFormWindow(QWidget
//      *parentWidget, Qt::WindowFlags flags)
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZN35QDesignerFormWindowManagerInterface16createFormWindowEP7QWidget6QFlagsIN2Qt10WindowTypeEE(
    QDesignerFormWindowManagerInterface *self,
    QWidget *parentWidget,
    int flags) {
  return self->createFormWindow(
      parentWidget,
      QFlags<Qt::WindowType>::fromInt(flags));
}

//  QDesignerFormEditorInterface *QDesignerFormWindowManagerInterface::core()
//      const
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_ZNK35QDesignerFormWindowManagerInterface4coreEv(
    const QDesignerFormWindowManagerInterface *self) {
  return self->core();
}

//  void QDesignerFormWindowManagerInterface::dragItems(const
//      QList<QDesignerDnDItemInterface *> &item_list)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface9dragItemsERK5QListIP25QDesignerDnDItemInterfaceE(
    QDesignerFormWindowManagerInterface *self,
    const QList<QDesignerDnDItemInterface *> *item_list) {
  self->dragItems(*item_list);
}

//  QPixmap QDesignerFormWindowManagerInterface::createPreviewPixmap() const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK35QDesignerFormWindowManagerInterface19createPreviewPixmapEv(
    const QDesignerFormWindowManagerInterface *self) {
  return new QPixmap(self->createPreviewPixmap());
}

//  void QDesignerFormWindowManagerInterface::formWindowAdded(QDesignerFormWi
//      ndowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface15formWindowAddedEP28QDesignerFormWindowInterface(
    QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowInterface *formWindow) {
  self->formWindowAdded(formWindow);
}

//  void QDesignerFormWindowManagerInterface::formWindowRemoved(QDesignerForm
//      WindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface17formWindowRemovedEP28QDesignerFormWindowInterface(
    QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowInterface *formWindow) {
  self->formWindowRemoved(formWindow);
}

//  void QDesignerFormWindowManagerInterface::activeFormWindowChanged(QDesign
//      erFormWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface23activeFormWindowChangedEP28QDesignerFormWindowInterface(
    QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowInterface *formWindow) {
  self->activeFormWindowChanged(formWindow);
}

//  void QDesignerFormWindowManagerInterface::formWindowSettingsChanged(QDesi
//      gnerFormWindowInterface *fw)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface25formWindowSettingsChangedEP28QDesignerFormWindowInterface(
    QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowInterface *fw) {
  self->formWindowSettingsChanged(fw);
}

//  void QDesignerFormWindowManagerInterface::addFormWindow(QDesignerFormWind
//      owInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface13addFormWindowEP28QDesignerFormWindowInterface(
    QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowInterface *formWindow) {
  self->addFormWindow(formWindow);
}

//  void QDesignerFormWindowManagerInterface::removeFormWindow(QDesignerFormW
//      indowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface16removeFormWindowEP28QDesignerFormWindowInterface(
    QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowInterface *formWindow) {
  self->removeFormWindow(formWindow);
}

//  void QDesignerFormWindowManagerInterface::setActiveFormWindow(QDesignerFo
//      rmWindowInterface *formWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface19setActiveFormWindowEP28QDesignerFormWindowInterface(
    QDesignerFormWindowManagerInterface *self,
    QDesignerFormWindowInterface *formWindow) {
  self->setActiveFormWindow(formWindow);
}

//  void QDesignerFormWindowManagerInterface::showPreview()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface11showPreviewEv(
    QDesignerFormWindowManagerInterface *self) {
  self->showPreview();
}

//  void QDesignerFormWindowManagerInterface::closeAllPreviews()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface16closeAllPreviewsEv(
    QDesignerFormWindowManagerInterface *self) {
  self->closeAllPreviews();
}

//  void QDesignerFormWindowManagerInterface::showPluginDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN35QDesignerFormWindowManagerInterface16showPluginDialogEv(
    QDesignerFormWindowManagerInterface *self) {
  self->showPluginDialog();
}

//  a Python function taken by a CuteQDesignerFormWindowManagerInterface, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerFormWindowManagerInterface(
    QDesignerFormWindowManagerInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerFormWindowManagerInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerFormWindowManagerInterface, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerFormWindowManagerInterface() {
  return &QDesignerFormWindowManagerInterface::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDesignerFormWindowManagerInterface::QDesignerFormWindowManagerInterface(
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QDesignerFormWindowManagerInterface *ritual_ZN35QDesignerFormWindowManagerInterfaceC1EP7QObject(
    QObject *parent) {
  return new CuteQDesignerFormWindowManagerInterface(parent);
}
