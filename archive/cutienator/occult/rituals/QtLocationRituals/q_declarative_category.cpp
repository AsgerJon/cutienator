//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativecategory_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativecategory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtLocation/qplacecategory.h>
#include <QtLocation/qplaceicon.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDeclarativeCategory that Python can take functions over in. Every QDeclarativeCategory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativeCategoryCall0)(const void *, int *);
typedef void (*CuteQDeclarativeCategoryCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeCategoryCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeCategoryCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeCategoryCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeCategoryCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeCategoryCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeCategoryCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeCategoryCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeCategory : public QDeclarativeCategory {
public:
  using QDeclarativeCategory::QDeclarativeCategory;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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

  //  void QDeclarativeCategory::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQDeclarativeCategoryCall0 call = reinterpret_cast<CuteQDeclarativeCategoryCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativeCategory::classBegin();
  }

  //  void QDeclarativeCategory::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQDeclarativeCategoryCall1 call = reinterpret_cast<CuteQDeclarativeCategoryCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativeCategory::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDeclarativeCategoryCall2 call = reinterpret_cast<CuteQDeclarativeCategoryCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQDeclarativeCategoryCall3 call = reinterpret_cast<CuteQDeclarativeCategoryCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDeclarativeCategoryCall4 call = reinterpret_cast<CuteQDeclarativeCategoryCall4>(taken[4]);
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
      CuteQDeclarativeCategoryCall5 call = reinterpret_cast<CuteQDeclarativeCategoryCall5>(taken[5]);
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
      CuteQDeclarativeCategoryCall6 call = reinterpret_cast<CuteQDeclarativeCategoryCall6>(taken[6]);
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
      CuteQDeclarativeCategoryCall7 call = reinterpret_cast<CuteQDeclarativeCategoryCall7>(taken[7]);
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
      CuteQDeclarativeCategoryCall8 call = reinterpret_cast<CuteQDeclarativeCategoryCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QDeclarativeCategory::metaObject();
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
    return QDeclarativeCategory::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeCategory::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QDeclarativeCategory10metaObjectEv(
    const QDeclarativeCategory *self) {
  return self->metaObject();
}

//  void *QDeclarativeCategory::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QDeclarativeCategory11qt_metacastEPKc(
    QDeclarativeCategory *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeCategory::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QDeclarativeCategory11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeCategory *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeCategory::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QDeclarativeCategory2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeCategory::tr(s, c, n));
}

//  QDeclarativeCategory::QDeclarativeCategory(QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeCategory *ritual_ZN20QDeclarativeCategoryC1EP7QObject(
    QObject *parent) {
  return new CuteQDeclarativeCategory(parent);
}

//  QDeclarativeCategory::QDeclarativeCategory(const QPlaceCategory
//      &category, QDeclarativeGeoServiceProvider *plugin, QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeCategory *ritual_ZN20QDeclarativeCategoryC1ERK14QPlaceCategoryP30QDeclarativeGeoServiceProviderP7QObject(
    const QPlaceCategory *category,
    QDeclarativeGeoServiceProvider *plugin,
    QObject *parent) {
  return new CuteQDeclarativeCategory(*category, plugin, parent);
}

//  QDeclarativeCategory::~QDeclarativeCategory()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategoryD1Ev(QDeclarativeCategory *self) {
  delete self;
}

//  void QDeclarativeCategory::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory10classBeginEv(
    QDeclarativeCategory *self) {
  self->classBegin();
}

//  void QDeclarativeCategory::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory17componentCompleteEv(
    QDeclarativeCategory *self) {
  self->componentComplete();
}

//  void QDeclarativeCategory::setPlugin(QDeclarativeGeoServiceProvider
//      *plugin)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory9setPluginEP30QDeclarativeGeoServiceProvider(
    QDeclarativeCategory *self,
    QDeclarativeGeoServiceProvider *plugin) {
  self->setPlugin(plugin);
}

//  QDeclarativeGeoServiceProvider *QDeclarativeCategory::plugin() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_ZNK20QDeclarativeCategory6pluginEv(
    const QDeclarativeCategory *self) {
  return self->plugin();
}

//  QPlaceCategory QDeclarativeCategory::category()
extern "C" Q_DECL_EXPORT
QPlaceCategory *ritual_ZN20QDeclarativeCategory8categoryEv(
    QDeclarativeCategory *self) {
  return new QPlaceCategory(self->category());
}

//  void QDeclarativeCategory::setCategory(const QPlaceCategory &category)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory11setCategoryERK14QPlaceCategory(
    QDeclarativeCategory *self,
    const QPlaceCategory *category) {
  self->setCategory(*category);
}

//  QString QDeclarativeCategory::categoryId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDeclarativeCategory10categoryIdEv(
    const QDeclarativeCategory *self) {
  return new QString(self->categoryId());
}

//  void QDeclarativeCategory::setCategoryId(const QString &catID)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory13setCategoryIdERK7QString(
    QDeclarativeCategory *self,
    const QString *catID) {
  self->setCategoryId(*catID);
}

//  QString QDeclarativeCategory::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDeclarativeCategory4nameEv(
    const QDeclarativeCategory *self) {
  return new QString(self->name());
}

//  void QDeclarativeCategory::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory7setNameERK7QString(
    QDeclarativeCategory *self,
    const QString *name) {
  self->setName(*name);
}

//  Visibility QDeclarativeCategory::visibility() const
extern "C" Q_DECL_EXPORT
QDeclarativeCategory::Visibility ritual_ZNK20QDeclarativeCategory10visibilityEv(
    const QDeclarativeCategory *self) {
  return self->visibility();
}

//  void QDeclarativeCategory::setVisibility(Visibility visibility)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory13setVisibilityENS_10VisibilityE(
    QDeclarativeCategory *self,
    QDeclarativeCategory::Visibility visibility) {
  self->setVisibility(visibility);
}

//  QPlaceIcon QDeclarativeCategory::icon() const
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZNK20QDeclarativeCategory4iconEv(
    const QDeclarativeCategory *self) {
  return new QPlaceIcon(self->icon());
}

//  void QDeclarativeCategory::setIcon(const QPlaceIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory7setIconERK10QPlaceIcon(
    QDeclarativeCategory *self,
    const QPlaceIcon *icon) {
  self->setIcon(*icon);
}

//  QString QDeclarativeCategory::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDeclarativeCategory11errorStringEv(
    const QDeclarativeCategory *self) {
  return new QString(self->errorString());
}

//  Status QDeclarativeCategory::status() const
extern "C" Q_DECL_EXPORT
QDeclarativeCategory::Status ritual_ZNK20QDeclarativeCategory6statusEv(
    const QDeclarativeCategory *self) {
  return self->status();
}

//  void QDeclarativeCategory::setStatus(Status status, const QString
//      &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory9setStatusENS_6StatusERK7QString(
    QDeclarativeCategory *self,
    QDeclarativeCategory::Status status,
    const QString *errorString) {
  self->setStatus(status, *errorString);
}

//  void QDeclarativeCategory::save(const QString &parentId)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory4saveERK7QString(
    QDeclarativeCategory *self,
    const QString *parentId) {
  self->save(*parentId);
}

//  void QDeclarativeCategory::remove()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory6removeEv(QDeclarativeCategory *self) {
  self->remove();
}

//  void QDeclarativeCategory::pluginChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory13pluginChangedEv(
    QDeclarativeCategory *self) {
  self->pluginChanged();
}

//  void QDeclarativeCategory::categoryIdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory17categoryIdChangedEv(
    QDeclarativeCategory *self) {
  self->categoryIdChanged();
}

//  void QDeclarativeCategory::nameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory11nameChangedEv(
    QDeclarativeCategory *self) {
  self->nameChanged();
}

//  void QDeclarativeCategory::visibilityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory17visibilityChangedEv(
    QDeclarativeCategory *self) {
  self->visibilityChanged();
}

//  void QDeclarativeCategory::iconChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory11iconChangedEv(
    QDeclarativeCategory *self) {
  self->iconChanged();
}

//  void QDeclarativeCategory::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory13statusChangedEv(
    QDeclarativeCategory *self) {
  self->statusChanged();
}

//  void QDeclarativeCategory::replyFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory13replyFinishedEv(
    QDeclarativeCategory *self) {
  self->replyFinished();
}

//  void QDeclarativeCategory::pluginReady()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDeclarativeCategory11pluginReadyEv(
    QDeclarativeCategory *self) {
  self->pluginReady();
}

//  QPlaceManager *QDeclarativeCategory::manager()
extern "C" Q_DECL_EXPORT
QPlaceManager *ritual_ZN20QDeclarativeCategory7managerEv(
    QDeclarativeCategory *self) {
  return self->manager();
}

//  QDeclarativeCategory as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QDeclarativeCategory_QQmlParserStatus(
    QDeclarativeCategory *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQDeclarativeCategory, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeCategory(
    QDeclarativeCategory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeCategory *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeCategory, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeCategory() {
  return &QDeclarativeCategory::staticMetaObject;
}

//  void QDeclarativeCategory::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDeclarativeCategory10classBeginEv(
    QDeclarativeCategory *self) {
  self->QDeclarativeCategory::classBegin();
}

//  void QDeclarativeCategory::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDeclarativeCategory17componentCompleteEv(
    QDeclarativeCategory *self) {
  self->QDeclarativeCategory::componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QPlaceCategory QDeclarativeCategory::m_category
extern "C" Q_DECL_EXPORT
QPlaceCategory *ritual_get_20QDeclarativeCategory10m_category(
    QDeclarativeCategory *self) {
  return &self->m_category;
}

//  writes the data member QPlaceCategory QDeclarativeCategory::m_category
extern "C" Q_DECL_EXPORT
void ritual_set_20QDeclarativeCategory10m_category(
    QDeclarativeCategory *self,
    const QPlaceCategory *value) {
  self->m_category = *value;
}

//  reads the data member QDeclarativeGeoServiceProvider *
//      QDeclarativeCategory::m_plugin
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_get_20QDeclarativeCategory8m_plugin(
    QDeclarativeCategory *self) {
  return self->m_plugin;
}

//  writes the data member QDeclarativeGeoServiceProvider *
//      QDeclarativeCategory::m_plugin
extern "C" Q_DECL_EXPORT
void ritual_set_20QDeclarativeCategory8m_plugin(
    QDeclarativeCategory *self,
    QDeclarativeGeoServiceProvider *value) {
  self->m_plugin = value;
}

//  reads the data member QPlaceReply * QDeclarativeCategory::m_reply
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_get_20QDeclarativeCategory7m_reply(
    QDeclarativeCategory *self) {
  return self->m_reply;
}

//  writes the data member QPlaceReply * QDeclarativeCategory::m_reply
extern "C" Q_DECL_EXPORT
void ritual_set_20QDeclarativeCategory7m_reply(
    QDeclarativeCategory *self,
    QPlaceReply *value) {
  self->m_reply = value;
}

//  reads the data member bool QDeclarativeCategory::m_complete
extern "C" Q_DECL_EXPORT
bool ritual_get_20QDeclarativeCategory10m_complete(
    QDeclarativeCategory *self) {
  return self->m_complete;
}

//  writes the data member bool QDeclarativeCategory::m_complete
extern "C" Q_DECL_EXPORT
void ritual_set_20QDeclarativeCategory10m_complete(
    QDeclarativeCategory *self,
    bool value) {
  self->m_complete = value;
}

//  reads the data member Status QDeclarativeCategory::m_status
extern "C" Q_DECL_EXPORT
QDeclarativeCategory::Status ritual_get_20QDeclarativeCategory8m_status(
    QDeclarativeCategory *self) {
  return self->m_status;
}

//  writes the data member Status QDeclarativeCategory::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_20QDeclarativeCategory8m_status(
    QDeclarativeCategory *self,
    QDeclarativeCategory::Status value) {
  self->m_status = value;
}

//  reads the data member QString QDeclarativeCategory::m_errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QDeclarativeCategory13m_errorString(
    QDeclarativeCategory *self) {
  return new QString(self->m_errorString);
}

//  writes the data member QString QDeclarativeCategory::m_errorString
extern "C" Q_DECL_EXPORT
void ritual_set_20QDeclarativeCategory13m_errorString(
    QDeclarativeCategory *self,
    const QString *value) {
  self->m_errorString = *value;
}

//  QList<QDeclarativeCategory *>::QList()
extern "C" Q_DECL_EXPORT
QList<QDeclarativeCategory *> *ritual_list_make_QDeclarativeCategory_ptr() {
  return new QList<QDeclarativeCategory *>();
}

//  void QList<QDeclarativeCategory *>::append(const QDeclarativeCategory *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDeclarativeCategory_ptr(
    QList<QDeclarativeCategory *> *self,
    QDeclarativeCategory *element) {
  self->append(element);
}

//  qsizetype QList<QDeclarativeCategory *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDeclarativeCategory_ptr(
    const QList<QDeclarativeCategory *> *self) {
  return self->size();
}

//  const QDeclarativeCategory * &QList<QDeclarativeCategory *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QDeclarativeCategory *ritual_list_at_QDeclarativeCategory_ptr(
    const QList<QDeclarativeCategory *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QDeclarativeCategory *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDeclarativeCategory_ptr(
    QList<QDeclarativeCategory *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QDeclarativeCategory *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDeclarativeCategory_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QDeclarativeCategory *>>());
}

//  the QMetaSequence of QList<QDeclarativeCategory *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDeclarativeCategory_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDeclarativeCategory *>>());
}
