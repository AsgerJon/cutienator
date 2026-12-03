//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_formwindowmanager_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_formwindowmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A qdesigner_internal::QDesignerFormWindowManager that Python can take functions over in. Every qdesigner_internal::QDesignerFormWindowManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall0)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall1)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall2)(const void *, int, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall3)(const void *, int, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall4)(const void *, int *);
typedef int (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall5)(const void *, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall6)(const void *, int, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall7)(const void *, QWidget *, int, int *);
typedef void * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall8)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall9)(const void *, const QList<QDesignerDnDItemInterface *> *, int *);
typedef const QPixmap * (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall10)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall11)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall12)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall13)(const void *, QDesignerFormWindowInterface *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall14)(const void *, int *);
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall15)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall17)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall18)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall19)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall20)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerFormWindowManagerCall22)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_QDesignerFormWindowManager : public qdesigner_internal::QDesignerFormWindowManager {
public:
  using qdesigner_internal::QDesignerFormWindowManager::QDesignerFormWindowManager;
  void *taken[23] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK18qdesigner_internal26QDesignerFormWindowManager14previewManagerEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16showPluginDialogEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface6actionENS_6ActionE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface11actionGroupENS_11ActionGroupE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface16activeFormWindowEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface15formWindowCountEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface10formWindowEi")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16createFormWindowEP7QWidget6QFlagsIN2Qt10WindowTypeEE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface4coreEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface9dragItemsERK5QListIP25QDesignerDnDItemInterfaceE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK35QDesignerFormWindowManagerInterface19createPreviewPixmapEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface13addFormWindowEP28QDesignerFormWindowInterface")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16removeFormWindowEP28QDesignerFormWindowInterface")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface19setActiveFormWindowEP28QDesignerFormWindowInterface")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface11showPreviewEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN35QDesignerFormWindowManagerInterface16closeAllPreviewsEv")) {
      taken[15] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  PreviewManager
  //      *qdesigner_internal::QDesignerFormWindowManager::previewManager()
  //      const
  qdesigner_internal::PreviewManager *previewManager() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<qdesigner_internal::PreviewManager *>(cuteGiven);
    }
    return nullptr;
  }

  //  void
  //      qdesigner_internal::QDesignerFormWindowManager::showPluginDialog(
  //      )
  void showPluginDialog() override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    qdesigner_internal::QDesignerFormWindowManager::showPluginDialog();
  }

  //  QAction *QDesignerFormWindowManagerInterface::action(Action action)
  //      const
  QAction *action(
      QDesignerFormWindowManagerInterface::Action action) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall2>(taken[2]);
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
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, static_cast<int>(actionGroup), &cuteHandled);
      if (cuteHandled) return static_cast<QActionGroup *>(cuteGiven);
    }
    return nullptr;
  }

  //  QDesignerFormWindowInterface
  //      *QDesignerFormWindowManagerInterface::activeFormWindow() const
  QDesignerFormWindowInterface *activeFormWindow() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormWindowInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  int QDesignerFormWindowManagerInterface::formWindowCount() const
  int formWindowCount() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  QDesignerFormWindowInterface
  //      *QDesignerFormWindowManagerInterface::formWindow(int index) const
  QDesignerFormWindowInterface *formWindow(int index) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, parentWidget, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormWindowInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  QDesignerFormEditorInterface
  //      *QDesignerFormWindowManagerInterface::core() const
  QDesignerFormEditorInterface *core() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerFormEditorInterface *>(cuteGiven);
    }
    return nullptr;
  }

  //  void QDesignerFormWindowManagerInterface::dragItems(const
  //      QList<QDesignerDnDItemInterface *> &item_list)
  void dragItems(
      const QList<QDesignerDnDItemInterface *> &item_list) override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall9>(taken[9]);
      cuteCall(this, &item_list, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QPixmap QDesignerFormWindowManagerInterface::createPreviewPixmap()
  //      const
  QPixmap createPreviewPixmap() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall10 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall10>(taken[10]);
      const QPixmap * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPixmap();
  }

  //  void QDesignerFormWindowManagerInterface::addFormWindow(QDesignerForm
  //      WindowInterface *formWindow)
  void addFormWindow(QDesignerFormWindowInterface *formWindow) override {
    if (taken[11]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall11 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall11>(taken[11]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::removeFormWindow(QDesignerF
  //      ormWindowInterface *formWindow)
  void removeFormWindow(QDesignerFormWindowInterface *formWindow) override {
    if (taken[12]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall12 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall12>(taken[12]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::setActiveFormWindow(QDesign
  //      erFormWindowInterface *formWindow)
  void setActiveFormWindow(
      QDesignerFormWindowInterface *formWindow) override {
    if (taken[13]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall13 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall13>(taken[13]);
      cuteCall(this, formWindow, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::showPreview()
  void showPreview() override {
    if (taken[14]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall14 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall14>(taken[14]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerFormWindowManagerInterface::closeAllPreviews()
  void closeAllPreviews() override {
    if (taken[15]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall15 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall16 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall17 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall18 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall19 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall20 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall21 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall21>(taken[21]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[22]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerFormWindowManagerCall22 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerFormWindowManagerCall22>(taken[22]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::QDesignerFormWindowManager::metaObject();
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
    return qdesigner_internal::QDesignerFormWindowManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *qdesigner_internal::QDesignerFormWindowManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal26QDesignerFormWindowManager10metaObjectEv(
    const qdesigner_internal::QDesignerFormWindowManager *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::QDesignerFormWindowManager::qt_metacast(const
//      char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal26QDesignerFormWindowManager11qt_metacastEPKc(
    qdesigner_internal::QDesignerFormWindowManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::QDesignerFormWindowManager::qt_metacall(QMetaObje
//      ct::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal26QDesignerFormWindowManager11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::QDesignerFormWindowManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::QDesignerFormWindowManager::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal26QDesignerFormWindowManager2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      qdesigner_internal::QDesignerFormWindowManager::tr(
          s,
          c,
          n));
}

//  qdesigner_internal::QDesignerFormWindowManager::~QDesignerFormWindowManag
//      er()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal26QDesignerFormWindowManagerD1Ev(
    qdesigner_internal::QDesignerFormWindowManager *self) {
  delete self;
}

//  PreviewManager
//      *qdesigner_internal::QDesignerFormWindowManager::previewManager()
//      const
extern "C" Q_DECL_EXPORT
qdesigner_internal::PreviewManager *ritual_ZNK18qdesigner_internal26QDesignerFormWindowManager14previewManagerEv(
    const qdesigner_internal::QDesignerFormWindowManager *self) {
  return self->previewManager();
}

//  void qdesigner_internal::QDesignerFormWindowManager::showPluginDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal26QDesignerFormWindowManager16showPluginDialogEv(
    qdesigner_internal::QDesignerFormWindowManager *self) {
  self->showPluginDialog();
}

//  a Python function taken by a
//      Cuteqdesigner_internal_QDesignerFormWindowManager, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_QDesignerFormWindowManager(
    qdesigner_internal::QDesignerFormWindowManager *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_QDesignerFormWindowManager *>(self)->take(key, call);
}

//  the method list moc wrote for
//      qdesigner_internal::QDesignerFormWindowManager, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_QDesignerFormWindowManager() {
  return &qdesigner_internal::QDesignerFormWindowManager::staticMetaObject;
}

//  void qdesigner_internal::QDesignerFormWindowManager::showPluginDialog()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal26QDesignerFormWindowManager16showPluginDialogEv(
    qdesigner_internal::QDesignerFormWindowManager *self) {
  self->qdesigner_internal::QDesignerFormWindowManager::showPluginDialog();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member void *
//      qdesigner_internal::QDesignerFormWindowManager::m_unused
extern "C" Q_DECL_EXPORT
void *ritual_get_18qdesigner_internal26QDesignerFormWindowManager8m_unused(
    qdesigner_internal::QDesignerFormWindowManager *self) {
  return self->m_unused;
}

//  writes the data member void *
//      qdesigner_internal::QDesignerFormWindowManager::m_unused
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal26QDesignerFormWindowManager8m_unused(
    qdesigner_internal::QDesignerFormWindowManager *self,
    void *value) {
  self->m_unused = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qdesigner_internal::QDesignerFormWindowManager::QDesignerFormWindowManage
//      r(QObject *parent)
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerFormWindowManager *ritual_ZN18qdesigner_internal26QDesignerFormWindowManagerC1EP7QObject(
    QObject *parent) {
  return new Cuteqdesigner_internal_QDesignerFormWindowManager(parent);
}
