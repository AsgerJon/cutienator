//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/previewmanager_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/previewmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A qdesigner_internal::PreviewManager that Python can take functions over in. Every qdesigner_internal::PreviewManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_PreviewManagerCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*Cuteqdesigner_internal_PreviewManagerCall1)(const void *, const QWidget *, int *);
typedef void * (*Cuteqdesigner_internal_PreviewManagerCall2)(const void *, const QDesignerFormWindowInterface *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_PreviewManagerCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_PreviewManagerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_PreviewManagerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_PreviewManagerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_PreviewManagerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_PreviewManagerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_PreviewManager : public qdesigner_internal::PreviewManager {
public:
  using qdesigner_internal::PreviewManager::PreviewManager;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK18qdesigner_internal14PreviewManager18previewWindowFlagsEPK7QWidget")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18qdesigner_internal14PreviewManager25createDeviceSkinContainerEPK28QDesignerFormWindowInterface")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool qdesigner_internal::PreviewManager::eventFilter(QObject
  //      *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall0 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall0>(taken[0]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return qdesigner_internal::PreviewManager::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  Qt::WindowFlags
  //      qdesigner_internal::PreviewManager::previewWindowFlags(const
  //      QWidget *widget) const
  Qt::WindowFlags previewWindowFlags(const QWidget *widget) const override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall1 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall1>(taken[1]);
      int given = call(this, widget, &handled);
      if (handled) return QFlags<Qt::WindowType>::fromInt(given);
    }
    return qdesigner_internal::PreviewManager::previewWindowFlags(widget);
  }

  //  QWidget
  //      *qdesigner_internal::PreviewManager::createDeviceSkinContainer(co
  //      nst QDesignerFormWindowInterface *a0) const
  QWidget *createDeviceSkinContainer(
      const QDesignerFormWindowInterface *a0) const override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall2 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall2>(taken[2]);
      void * given = call(this, a0, &handled);
      if (handled) return static_cast<QWidget *>(given);
    }
    return qdesigner_internal::PreviewManager::createDeviceSkinContainer(a0);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall3 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall4 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall5 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall6 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall7 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      Cuteqdesigner_internal_PreviewManagerCall8 call = reinterpret_cast<Cuteqdesigner_internal_PreviewManagerCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::PreviewManager::metaObject();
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
    return qdesigner_internal::PreviewManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::PreviewManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal14PreviewManager10metaObjectEv(
    const qdesigner_internal::PreviewManager *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::PreviewManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal14PreviewManager11qt_metacastEPKc(
    qdesigner_internal::PreviewManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString qdesigner_internal::PreviewManager::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal14PreviewManager2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::PreviewManager::tr(s, c, n));
}

//  Qt::WindowFlags
//      qdesigner_internal::PreviewManager::previewWindowFlags(const QWidget
//      *widget) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal14PreviewManager18previewWindowFlagsEPK7QWidget(
    const qdesigner_internal::PreviewManager *self,
    const QWidget *widget) {
  return static_cast<int>(self->previewWindowFlags(widget).toInt());
}

//  QWidget
//      *qdesigner_internal::PreviewManager::createDeviceSkinContainer(const
//      QDesignerFormWindowInterface *a0) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal14PreviewManager25createDeviceSkinContainerEPK28QDesignerFormWindowInterface(
    const qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *a0) {
  return self->createDeviceSkinContainer(a0);
}

//  a Python function taken by a Cuteqdesigner_internal_PreviewManager, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_PreviewManager(
    qdesigner_internal::PreviewManager *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_PreviewManager *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::PreviewManager, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_PreviewManager() {
  return &qdesigner_internal::PreviewManager::staticMetaObject;
}

//  bool qdesigner_internal::PreviewManager::eventFilter(QObject *watched,
//      QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18qdesigner_internal14PreviewManager11eventFilterEP7QObjectP6QEvent(
    qdesigner_internal::PreviewManager *self,
    QObject *watched,
    QEvent *event) {
  return self->qdesigner_internal::PreviewManager::eventFilter(
      watched,
      event);
}

//  Qt::WindowFlags
//      qdesigner_internal::PreviewManager::previewWindowFlags(const QWidget
//      *widget) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18qdesigner_internal14PreviewManager18previewWindowFlagsEPK7QWidget(
    const qdesigner_internal::PreviewManager *self,
    const QWidget *widget) {
  return static_cast<int>(
      self->qdesigner_internal::PreviewManager::previewWindowFlags(
          widget).toInt());
}

//  QWidget
//      *qdesigner_internal::PreviewManager::createDeviceSkinContainer(const
//      QDesignerFormWindowInterface *a0) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_own_ZNK18qdesigner_internal14PreviewManager25createDeviceSkinContainerEPK28QDesignerFormWindowInterface(
    const qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *a0) {
  return self->qdesigner_internal::PreviewManager::createDeviceSkinContainer(
      a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtGui/qpixmap.h>

//  qdesigner_internal::PreviewManager::PreviewManager(PreviewMode mode,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PreviewManager *ritual_ZN18qdesigner_internal14PreviewManagerC1ENS0_11PreviewModeEP7QObject(
    qdesigner_internal::PreviewManager::PreviewMode mode,
    QObject *parent) {
  return new Cuteqdesigner_internal_PreviewManager(mode, parent);
}

//  QWidget *qdesigner_internal::PreviewManager::showPreview(const
//      QDesignerFormWindowInterface *a0, const PreviewConfiguration &pc, int
//      deviceProfileIndex, QString *errorMessage)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN18qdesigner_internal14PreviewManager11showPreviewEPK28QDesignerFormWindowInterfaceRKNS_20PreviewConfigurationEiP7QString(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *a0,
    const qdesigner_internal::PreviewConfiguration *pc,
    int deviceProfileIndex,
    QString *errorMessage) {
  return self->showPreview(a0, *pc, deviceProfileIndex, errorMessage);
}

//  QWidget *qdesigner_internal::PreviewManager::showPreview(const
//      QDesignerFormWindowInterface *a0, const QString &style, int
//      deviceProfileIndex, QString *errorMessage)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN18qdesigner_internal14PreviewManager11showPreviewEPK28QDesignerFormWindowInterfaceRK7QStringiPS4_(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *a0,
    const QString *style,
    int deviceProfileIndex,
    QString *errorMessage) {
  return self->showPreview(a0, *style, deviceProfileIndex, errorMessage);
}

//  QWidget *qdesigner_internal::PreviewManager::showPreview(const
//      QDesignerFormWindowInterface *a0, const QString &style, QString
//      *errorMessage)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN18qdesigner_internal14PreviewManager11showPreviewEPK28QDesignerFormWindowInterfaceRK7QStringPS4_(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *a0,
    const QString *style,
    QString *errorMessage) {
  return self->showPreview(a0, *style, errorMessage);
}

//  int qdesigner_internal::PreviewManager::previewCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18qdesigner_internal14PreviewManager12previewCountEv(
    const qdesigner_internal::PreviewManager *self) {
  return self->previewCount();
}

//  QPixmap qdesigner_internal::PreviewManager::createPreviewPixmap(const
//      QDesignerFormWindowInterface *fw, const PreviewConfiguration &pc, int
//      deviceProfileIndex, QString *errorMessage)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN18qdesigner_internal14PreviewManager19createPreviewPixmapEPK28QDesignerFormWindowInterfaceRKNS_20PreviewConfigurationEiP7QString(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *fw,
    const qdesigner_internal::PreviewConfiguration *pc,
    int deviceProfileIndex,
    QString *errorMessage) {
  return new QPixmap(
      self->createPreviewPixmap(
          fw,
          *pc,
          deviceProfileIndex,
          errorMessage));
}

//  QPixmap qdesigner_internal::PreviewManager::createPreviewPixmap(const
//      QDesignerFormWindowInterface *fw, const QString &style, int
//      deviceProfileIndex, QString *errorMessage)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN18qdesigner_internal14PreviewManager19createPreviewPixmapEPK28QDesignerFormWindowInterfaceRK7QStringiPS4_(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *fw,
    const QString *style,
    int deviceProfileIndex,
    QString *errorMessage) {
  return new QPixmap(
      self->createPreviewPixmap(
          fw,
          *style,
          deviceProfileIndex,
          errorMessage));
}

//  QPixmap qdesigner_internal::PreviewManager::createPreviewPixmap(const
//      QDesignerFormWindowInterface *fw, const QString &style, QString
//      *errorMessage)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN18qdesigner_internal14PreviewManager19createPreviewPixmapEPK28QDesignerFormWindowInterfaceRK7QStringPS4_(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *fw,
    const QString *style,
    QString *errorMessage) {
  return new QPixmap(self->createPreviewPixmap(fw, *style, errorMessage));
}

//  bool qdesigner_internal::PreviewManager::eventFilter(QObject *watched,
//      QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal14PreviewManager11eventFilterEP7QObjectP6QEvent(
    qdesigner_internal::PreviewManager *self,
    QObject *watched,
    QEvent *event) {
  return self->eventFilter(watched, event);
}

//  void qdesigner_internal::PreviewManager::closeAllPreviews()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14PreviewManager16closeAllPreviewsEv(
    qdesigner_internal::PreviewManager *self) {
  self->closeAllPreviews();
}

//  void qdesigner_internal::PreviewManager::firstPreviewOpened()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14PreviewManager18firstPreviewOpenedEv(
    qdesigner_internal::PreviewManager *self) {
  self->firstPreviewOpened();
}

//  void qdesigner_internal::PreviewManager::lastPreviewClosed()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14PreviewManager17lastPreviewClosedEv(
    qdesigner_internal::PreviewManager *self) {
  self->lastPreviewClosed();
}

//  void qdesigner_internal::PreviewManager::slotZoomChanged(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14PreviewManager15slotZoomChangedEi(
    qdesigner_internal::PreviewManager *self,
    int a0) {
  self->slotZoomChanged(a0);
}

//  QWidget *qdesigner_internal::PreviewManager::raise(const
//      QDesignerFormWindowInterface *a0, const PreviewConfiguration &pc)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN18qdesigner_internal14PreviewManager5raiseEPK28QDesignerFormWindowInterfaceRKNS_20PreviewConfigurationE(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *a0,
    const qdesigner_internal::PreviewConfiguration *pc) {
  return self->raise(a0, *pc);
}

//  QWidget *qdesigner_internal::PreviewManager::createPreview(const
//      QDesignerFormWindowInterface *a0, const PreviewConfiguration &pc, int
//      deviceProfileIndex, QString *errorMessage, int initialZoom)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN18qdesigner_internal14PreviewManager13createPreviewEPK28QDesignerFormWindowInterfaceRKNS_20PreviewConfigurationEiP7QStringi(
    qdesigner_internal::PreviewManager *self,
    const QDesignerFormWindowInterface *a0,
    const qdesigner_internal::PreviewConfiguration *pc,
    int deviceProfileIndex,
    QString *errorMessage,
    int initialZoom) {
  return self->createPreview(
      a0,
      *pc,
      deviceProfileIndex,
      errorMessage,
      initialZoom);
}

//  void qdesigner_internal::PreviewManager::updatePreviewClosed(QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14PreviewManager19updatePreviewClosedEP7QWidget(
    qdesigner_internal::PreviewManager *self,
    QWidget *w) {
  self->updatePreviewClosed(w);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  int qdesigner_internal::PreviewManager::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal14PreviewManager11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::PreviewManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  qdesigner_internal::PreviewManager::~PreviewManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal14PreviewManagerD1Ev(
    qdesigner_internal::PreviewManager *self) {
  delete self;
}
