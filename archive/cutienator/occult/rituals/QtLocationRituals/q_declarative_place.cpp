//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativeplace_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qdeclarativeplace_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtLocation/qplace.h>
#include <QtLocation/qplaceratings.h>
#include <QtLocation/qplacesupplier.h>
#include <QtLocation/qplaceicon.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>

//  A QDeclarativePlace that Python can take functions over in. Every QDeclarativePlace
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativePlaceCall0)(const void *, int *);
typedef void (*CuteQDeclarativePlaceCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativePlaceCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativePlaceCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativePlace : public QDeclarativePlace {
public:
  using QDeclarativePlace::QDeclarativePlace;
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

  //  void QDeclarativePlace::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQDeclarativePlaceCall0 call = reinterpret_cast<CuteQDeclarativePlaceCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePlace::classBegin();
  }

  //  void QDeclarativePlace::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQDeclarativePlaceCall1 call = reinterpret_cast<CuteQDeclarativePlaceCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QDeclarativePlace::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDeclarativePlaceCall2 call = reinterpret_cast<CuteQDeclarativePlaceCall2>(taken[2]);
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
      CuteQDeclarativePlaceCall3 call = reinterpret_cast<CuteQDeclarativePlaceCall3>(taken[3]);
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
      CuteQDeclarativePlaceCall4 call = reinterpret_cast<CuteQDeclarativePlaceCall4>(taken[4]);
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
      CuteQDeclarativePlaceCall5 call = reinterpret_cast<CuteQDeclarativePlaceCall5>(taken[5]);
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
      CuteQDeclarativePlaceCall6 call = reinterpret_cast<CuteQDeclarativePlaceCall6>(taken[6]);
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
      CuteQDeclarativePlaceCall7 call = reinterpret_cast<CuteQDeclarativePlaceCall7>(taken[7]);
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
      CuteQDeclarativePlaceCall8 call = reinterpret_cast<CuteQDeclarativePlaceCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QDeclarativePlace::metaObject();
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
    return QDeclarativePlace::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativePlace::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QDeclarativePlace10metaObjectEv(
    const QDeclarativePlace *self) {
  return self->metaObject();
}

//  void *QDeclarativePlace::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QDeclarativePlace11qt_metacastEPKc(
    QDeclarativePlace *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativePlace::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QDeclarativePlace11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativePlace *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativePlace::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QDeclarativePlace2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativePlace::tr(s, c, n));
}

//  QDeclarativePlace::QDeclarativePlace(QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativePlace *ritual_ZN17QDeclarativePlaceC1EP7QObject(
    QObject *parent) {
  return new CuteQDeclarativePlace(parent);
}

//  QDeclarativePlace::QDeclarativePlace(const QPlace &src,
//      QDeclarativeGeoServiceProvider *plugin, QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativePlace *ritual_ZN17QDeclarativePlaceC1ERK6QPlaceP30QDeclarativeGeoServiceProviderP7QObject(
    const QPlace *src,
    QDeclarativeGeoServiceProvider *plugin,
    QObject *parent) {
  return new CuteQDeclarativePlace(*src, plugin, parent);
}

//  QDeclarativePlace::~QDeclarativePlace()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlaceD1Ev(QDeclarativePlace *self) {
  delete self;
}

//  void QDeclarativePlace::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace10classBeginEv(QDeclarativePlace *self) {
  self->classBegin();
}

//  void QDeclarativePlace::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace17componentCompleteEv(
    QDeclarativePlace *self) {
  self->componentComplete();
}

//  void QDeclarativePlace::setPlugin(QDeclarativeGeoServiceProvider *plugin)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace9setPluginEP30QDeclarativeGeoServiceProvider(
    QDeclarativePlace *self,
    QDeclarativeGeoServiceProvider *plugin) {
  self->setPlugin(plugin);
}

//  QDeclarativeGeoServiceProvider *QDeclarativePlace::plugin() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_ZNK17QDeclarativePlace6pluginEv(
    const QDeclarativePlace *self) {
  return self->plugin();
}

//  QDeclarativePlaceReviewModel *QDeclarativePlace::reviewModel()
extern "C" Q_DECL_EXPORT
QDeclarativePlaceReviewModel *ritual_ZN17QDeclarativePlace11reviewModelEv(
    QDeclarativePlace *self) {
  return self->reviewModel();
}

//  QDeclarativePlaceImageModel *QDeclarativePlace::imageModel()
extern "C" Q_DECL_EXPORT
QDeclarativePlaceImageModel *ritual_ZN17QDeclarativePlace10imageModelEv(
    QDeclarativePlace *self) {
  return self->imageModel();
}

//  QDeclarativePlaceEditorialModel *QDeclarativePlace::editorialModel()
extern "C" Q_DECL_EXPORT
QDeclarativePlaceEditorialModel *ritual_ZN17QDeclarativePlace14editorialModelEv(
    QDeclarativePlace *self) {
  return self->editorialModel();
}

//  QPlace QDeclarativePlace::place() const
extern "C" Q_DECL_EXPORT
QPlace *ritual_ZNK17QDeclarativePlace5placeEv(
    const QDeclarativePlace *self) {
  return new QPlace(self->place());
}

//  void QDeclarativePlace::setPlace(const QPlace &src)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace8setPlaceERK6QPlace(
    QDeclarativePlace *self,
    const QPlace *src) {
  self->setPlace(*src);
}

//  QQmlListProperty<QDeclarativeCategory> QDeclarativePlace::categories()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QDeclarativeCategory> *ritual_ZN17QDeclarativePlace10categoriesEv(
    QDeclarativePlace *self) {
  return new QQmlListProperty<QDeclarativeCategory>(self->categories());
}

//  void
//      QDeclarativePlace::category_append(QQmlListProperty<QDeclarativeCateg
//      ory> *prop, QDeclarativeCategory *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace15category_appendEP16QQmlListPropertyI20QDeclarativeCategoryEPS1_(
    QQmlListProperty<QDeclarativeCategory> *prop,
    QDeclarativeCategory *value) {
  QDeclarativePlace::category_append(prop, value);
}

//  qsizetype
//      QDeclarativePlace::category_count(QQmlListProperty<QDeclarativeCatego
//      ry> *prop)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QDeclarativePlace14category_countEP16QQmlListPropertyI20QDeclarativeCategoryE(
    QQmlListProperty<QDeclarativeCategory> *prop) {
  return QDeclarativePlace::category_count(prop);
}

//  QDeclarativeCategory
//      *QDeclarativePlace::category_at(QQmlListProperty<QDeclarativeCategory
//      > *prop, qsizetype index)
extern "C" Q_DECL_EXPORT
QDeclarativeCategory *ritual_ZN17QDeclarativePlace11category_atEP16QQmlListPropertyI20QDeclarativeCategoryEx(
    QQmlListProperty<QDeclarativeCategory> *prop,
    qsizetype index) {
  return QDeclarativePlace::category_at(prop, index);
}

//  void
//      QDeclarativePlace::category_clear(QQmlListProperty<QDeclarativeCatego
//      ry> *prop)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace14category_clearEP16QQmlListPropertyI20QDeclarativeCategoryE(
    QQmlListProperty<QDeclarativeCategory> *prop) {
  QDeclarativePlace::category_clear(prop);
}

//  QDeclarativeGeoLocation *QDeclarativePlace::location() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoLocation *ritual_ZNK17QDeclarativePlace8locationEv(
    const QDeclarativePlace *self) {
  return self->location();
}

//  void QDeclarativePlace::setLocation(QDeclarativeGeoLocation *location)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace11setLocationEP23QDeclarativeGeoLocation(
    QDeclarativePlace *self,
    QDeclarativeGeoLocation *location) {
  self->setLocation(location);
}

//  QPlaceRatings QDeclarativePlace::ratings() const
extern "C" Q_DECL_EXPORT
QPlaceRatings *ritual_ZNK17QDeclarativePlace7ratingsEv(
    const QDeclarativePlace *self) {
  return new QPlaceRatings(self->ratings());
}

//  void QDeclarativePlace::setRatings(const QPlaceRatings &ratings)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace10setRatingsERK13QPlaceRatings(
    QDeclarativePlace *self,
    const QPlaceRatings *ratings) {
  self->setRatings(*ratings);
}

//  QPlaceSupplier QDeclarativePlace::supplier() const
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_ZNK17QDeclarativePlace8supplierEv(
    const QDeclarativePlace *self) {
  return new QPlaceSupplier(self->supplier());
}

//  void QDeclarativePlace::setSupplier(const QPlaceSupplier &supplier)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace11setSupplierERK14QPlaceSupplier(
    QDeclarativePlace *self,
    const QPlaceSupplier *supplier) {
  self->setSupplier(*supplier);
}

//  QPlaceIcon QDeclarativePlace::icon() const
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZNK17QDeclarativePlace4iconEv(
    const QDeclarativePlace *self) {
  return new QPlaceIcon(self->icon());
}

//  void QDeclarativePlace::setIcon(const QPlaceIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace7setIconERK10QPlaceIcon(
    QDeclarativePlace *self,
    const QPlaceIcon *icon) {
  self->setIcon(*icon);
}

//  QString QDeclarativePlace::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace4nameEv(
    const QDeclarativePlace *self) {
  return new QString(self->name());
}

//  void QDeclarativePlace::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace7setNameERK7QString(
    QDeclarativePlace *self,
    const QString *name) {
  self->setName(*name);
}

//  QString QDeclarativePlace::placeId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace7placeIdEv(
    const QDeclarativePlace *self) {
  return new QString(self->placeId());
}

//  void QDeclarativePlace::setPlaceId(const QString &placeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace10setPlaceIdERK7QString(
    QDeclarativePlace *self,
    const QString *placeId) {
  self->setPlaceId(*placeId);
}

//  QString QDeclarativePlace::attribution() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace11attributionEv(
    const QDeclarativePlace *self) {
  return new QString(self->attribution());
}

//  void QDeclarativePlace::setAttribution(const QString &attribution)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace14setAttributionERK7QString(
    QDeclarativePlace *self,
    const QString *attribution) {
  self->setAttribution(*attribution);
}

//  bool QDeclarativePlace::detailsFetched() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QDeclarativePlace14detailsFetchedEv(
    const QDeclarativePlace *self) {
  return self->detailsFetched();
}

//  Status QDeclarativePlace::status() const
extern "C" Q_DECL_EXPORT
QDeclarativePlace::Status ritual_ZNK17QDeclarativePlace6statusEv(
    const QDeclarativePlace *self) {
  return self->status();
}

//  void QDeclarativePlace::setStatus(Status status, const QString
//      &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace9setStatusENS_6StatusERK7QString(
    QDeclarativePlace *self,
    QDeclarativePlace::Status status,
    const QString *errorString) {
  self->setStatus(status, *errorString);
}

//  void QDeclarativePlace::getDetails()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace10getDetailsEv(QDeclarativePlace *self) {
  self->getDetails();
}

//  void QDeclarativePlace::save()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace4saveEv(QDeclarativePlace *self) {
  self->save();
}

//  void QDeclarativePlace::remove()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace6removeEv(QDeclarativePlace *self) {
  self->remove();
}

//  QString QDeclarativePlace::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace11errorStringEv(
    const QDeclarativePlace *self) {
  return new QString(self->errorString());
}

//  QString QDeclarativePlace::primaryPhone() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace12primaryPhoneEv(
    const QDeclarativePlace *self) {
  return new QString(self->primaryPhone());
}

//  QString QDeclarativePlace::primaryFax() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace10primaryFaxEv(
    const QDeclarativePlace *self) {
  return new QString(self->primaryFax());
}

//  QString QDeclarativePlace::primaryEmail() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace12primaryEmailEv(
    const QDeclarativePlace *self) {
  return new QString(self->primaryEmail());
}

//  QUrl QDeclarativePlace::primaryWebsite() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK17QDeclarativePlace14primaryWebsiteEv(
    const QDeclarativePlace *self) {
  return new QUrl(self->primaryWebsite());
}

//  QQmlPropertyMap *QDeclarativePlace::extendedAttributes() const
extern "C" Q_DECL_EXPORT
QQmlPropertyMap *ritual_ZNK17QDeclarativePlace18extendedAttributesEv(
    const QDeclarativePlace *self) {
  return self->extendedAttributes();
}

//  QDeclarativeContactDetails *QDeclarativePlace::contactDetails() const
extern "C" Q_DECL_EXPORT
QDeclarativeContactDetails *ritual_ZNK17QDeclarativePlace14contactDetailsEv(
    const QDeclarativePlace *self) {
  return self->contactDetails();
}

//  Visibility QDeclarativePlace::visibility() const
extern "C" Q_DECL_EXPORT
QDeclarativePlace::Visibility ritual_ZNK17QDeclarativePlace10visibilityEv(
    const QDeclarativePlace *self) {
  return self->visibility();
}

//  void QDeclarativePlace::setVisibility(Visibility visibility)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace13setVisibilityENS_10VisibilityE(
    QDeclarativePlace *self,
    QDeclarativePlace::Visibility visibility) {
  self->setVisibility(visibility);
}

//  QDeclarativePlace *QDeclarativePlace::favorite() const
extern "C" Q_DECL_EXPORT
QDeclarativePlace *ritual_ZNK17QDeclarativePlace8favoriteEv(
    const QDeclarativePlace *self) {
  return self->favorite();
}

//  void QDeclarativePlace::setFavorite(QDeclarativePlace *favorite)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace11setFavoriteEPS_(
    QDeclarativePlace *self,
    QDeclarativePlace *favorite) {
  self->setFavorite(favorite);
}

//  void QDeclarativePlace::copyFrom(QDeclarativePlace *original)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace8copyFromEPS_(
    QDeclarativePlace *self,
    QDeclarativePlace *original) {
  self->copyFrom(original);
}

//  void QDeclarativePlace::initializeFavorite(QDeclarativeGeoServiceProvider
//      *plugin)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace18initializeFavoriteEP30QDeclarativeGeoServiceProvider(
    QDeclarativePlace *self,
    QDeclarativeGeoServiceProvider *plugin) {
  self->initializeFavorite(plugin);
}

//  void QDeclarativePlace::pluginChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace13pluginChangedEv(QDeclarativePlace *self) {
  self->pluginChanged();
}

//  void QDeclarativePlace::categoriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace17categoriesChangedEv(
    QDeclarativePlace *self) {
  self->categoriesChanged();
}

//  void QDeclarativePlace::locationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace15locationChangedEv(
    QDeclarativePlace *self) {
  self->locationChanged();
}

//  void QDeclarativePlace::ratingsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace14ratingsChangedEv(
    QDeclarativePlace *self) {
  self->ratingsChanged();
}

//  void QDeclarativePlace::supplierChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace15supplierChangedEv(
    QDeclarativePlace *self) {
  self->supplierChanged();
}

//  void QDeclarativePlace::iconChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace11iconChangedEv(QDeclarativePlace *self) {
  self->iconChanged();
}

//  void QDeclarativePlace::nameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace11nameChangedEv(QDeclarativePlace *self) {
  self->nameChanged();
}

//  void QDeclarativePlace::placeIdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace14placeIdChangedEv(
    QDeclarativePlace *self) {
  self->placeIdChanged();
}

//  void QDeclarativePlace::attributionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace18attributionChangedEv(
    QDeclarativePlace *self) {
  self->attributionChanged();
}

//  void QDeclarativePlace::detailsFetchedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace21detailsFetchedChangedEv(
    QDeclarativePlace *self) {
  self->detailsFetchedChanged();
}

//  void QDeclarativePlace::reviewModelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace18reviewModelChangedEv(
    QDeclarativePlace *self) {
  self->reviewModelChanged();
}

//  void QDeclarativePlace::imageModelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace17imageModelChangedEv(
    QDeclarativePlace *self) {
  self->imageModelChanged();
}

//  void QDeclarativePlace::editorialModelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace21editorialModelChangedEv(
    QDeclarativePlace *self) {
  self->editorialModelChanged();
}

//  void QDeclarativePlace::primaryPhoneChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace19primaryPhoneChangedEv(
    QDeclarativePlace *self) {
  self->primaryPhoneChanged();
}

//  void QDeclarativePlace::primaryFaxChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace17primaryFaxChangedEv(
    QDeclarativePlace *self) {
  self->primaryFaxChanged();
}

//  void QDeclarativePlace::primaryEmailChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace19primaryEmailChangedEv(
    QDeclarativePlace *self) {
  self->primaryEmailChanged();
}

//  void QDeclarativePlace::primaryWebsiteChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace21primaryWebsiteChangedEv(
    QDeclarativePlace *self) {
  self->primaryWebsiteChanged();
}

//  void QDeclarativePlace::extendedAttributesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace25extendedAttributesChangedEv(
    QDeclarativePlace *self) {
  self->extendedAttributesChanged();
}

//  void QDeclarativePlace::contactDetailsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace21contactDetailsChangedEv(
    QDeclarativePlace *self) {
  self->contactDetailsChanged();
}

//  void QDeclarativePlace::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace13statusChangedEv(QDeclarativePlace *self) {
  self->statusChanged();
}

//  void QDeclarativePlace::visibilityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace17visibilityChangedEv(
    QDeclarativePlace *self) {
  self->visibilityChanged();
}

//  void QDeclarativePlace::favoriteChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace15favoriteChangedEv(
    QDeclarativePlace *self) {
  self->favoriteChanged();
}

//  void QDeclarativePlace::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace8finishedEv(QDeclarativePlace *self) {
  self->finished();
}

//  void QDeclarativePlace::contactsModified(const QString &a0, const
//      QVariant &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace16contactsModifiedERK7QStringRK8QVariant(
    QDeclarativePlace *self,
    const QString *a0,
    const QVariant *a1) {
  self->contactsModified(*a0, *a1);
}

//  void QDeclarativePlace::pluginReady()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace11pluginReadyEv(QDeclarativePlace *self) {
  self->pluginReady();
}

//  void QDeclarativePlace::cleanupDeletedCategories()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace24cleanupDeletedCategoriesEv(
    QDeclarativePlace *self) {
  self->cleanupDeletedCategories();
}

//  void QDeclarativePlace::synchronizeCategories()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace21synchronizeCategoriesEv(
    QDeclarativePlace *self) {
  self->synchronizeCategories();
}

//  void QDeclarativePlace::pullExtendedAttributes()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace22pullExtendedAttributesEv(
    QDeclarativePlace *self) {
  self->pullExtendedAttributes();
}

//  void QDeclarativePlace::synchronizeContacts()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace19synchronizeContactsEv(
    QDeclarativePlace *self) {
  self->synchronizeContacts();
}

//  void QDeclarativePlace::primarySignalsEmission(const QString &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QDeclarativePlace22primarySignalsEmissionERK7QString(
    QDeclarativePlace *self,
    const QString *type) {
  self->primarySignalsEmission(*type);
}

//  QString QDeclarativePlace::primaryValue(const QString &contactType) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QDeclarativePlace12primaryValueERK7QString(
    const QDeclarativePlace *self,
    const QString *contactType) {
  return new QString(self->primaryValue(*contactType));
}

//  QPlaceManager *QDeclarativePlace::manager()
extern "C" Q_DECL_EXPORT
QPlaceManager *ritual_ZN17QDeclarativePlace7managerEv(
    QDeclarativePlace *self) {
  return self->manager();
}

//  QDeclarativePlace as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QDeclarativePlace_QQmlParserStatus(
    QDeclarativePlace *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQDeclarativePlace, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativePlace(
    QDeclarativePlace *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativePlace *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativePlace, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativePlace() {
  return &QDeclarativePlace::staticMetaObject;
}

//  void QDeclarativePlace::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QDeclarativePlace10classBeginEv(
    QDeclarativePlace *self) {
  self->QDeclarativePlace::classBegin();
}

//  void QDeclarativePlace::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QDeclarativePlace17componentCompleteEv(
    QDeclarativePlace *self) {
  self->QDeclarativePlace::componentComplete();
}

//  a QQmlListProperty<QDeclarativeCategory> a ritual of QDeclarativePlace
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativePlace__QQmlListProperty_QDeclarativeCategory(
    QQmlListProperty<QDeclarativeCategory> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/private/qdeclarativecategory_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QDeclarativeCategory *>
//      QDeclarativePlace::m_categories
extern "C" Q_DECL_EXPORT
QList<QDeclarativeCategory *> *ritual_get_17QDeclarativePlace12m_categories(
    QDeclarativePlace *self) {
  return &self->m_categories;
}

//  writes the data member QList<QDeclarativeCategory *>
//      QDeclarativePlace::m_categories
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace12m_categories(
    QDeclarativePlace *self,
    const QList<QDeclarativeCategory *> *value) {
  self->m_categories = *value;
}

//  reads the data member QDeclarativeGeoLocation *
//      QDeclarativePlace::m_location
extern "C" Q_DECL_EXPORT
QDeclarativeGeoLocation *ritual_get_17QDeclarativePlace10m_location(
    QDeclarativePlace *self) {
  return self->m_location;
}

//  writes the data member QDeclarativeGeoLocation *
//      QDeclarativePlace::m_location
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace10m_location(
    QDeclarativePlace *self,
    QDeclarativeGeoLocation *value) {
  self->m_location = value;
}

//  reads the data member QDeclarativePlaceReviewModel *
//      QDeclarativePlace::m_reviewModel
extern "C" Q_DECL_EXPORT
QDeclarativePlaceReviewModel *ritual_get_17QDeclarativePlace13m_reviewModel(
    QDeclarativePlace *self) {
  return self->m_reviewModel;
}

//  writes the data member QDeclarativePlaceReviewModel *
//      QDeclarativePlace::m_reviewModel
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace13m_reviewModel(
    QDeclarativePlace *self,
    QDeclarativePlaceReviewModel *value) {
  self->m_reviewModel = value;
}

//  reads the data member QDeclarativePlaceImageModel *
//      QDeclarativePlace::m_imageModel
extern "C" Q_DECL_EXPORT
QDeclarativePlaceImageModel *ritual_get_17QDeclarativePlace12m_imageModel(
    QDeclarativePlace *self) {
  return self->m_imageModel;
}

//  writes the data member QDeclarativePlaceImageModel *
//      QDeclarativePlace::m_imageModel
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace12m_imageModel(
    QDeclarativePlace *self,
    QDeclarativePlaceImageModel *value) {
  self->m_imageModel = value;
}

//  reads the data member QDeclarativePlaceEditorialModel *
//      QDeclarativePlace::m_editorialModel
extern "C" Q_DECL_EXPORT
QDeclarativePlaceEditorialModel *ritual_get_17QDeclarativePlace16m_editorialModel(
    QDeclarativePlace *self) {
  return self->m_editorialModel;
}

//  writes the data member QDeclarativePlaceEditorialModel *
//      QDeclarativePlace::m_editorialModel
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace16m_editorialModel(
    QDeclarativePlace *self,
    QDeclarativePlaceEditorialModel *value) {
  self->m_editorialModel = value;
}

//  reads the data member QQmlPropertyMap *
//      QDeclarativePlace::m_extendedAttributes
extern "C" Q_DECL_EXPORT
QQmlPropertyMap *ritual_get_17QDeclarativePlace20m_extendedAttributes(
    QDeclarativePlace *self) {
  return self->m_extendedAttributes;
}

//  writes the data member QQmlPropertyMap *
//      QDeclarativePlace::m_extendedAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace20m_extendedAttributes(
    QDeclarativePlace *self,
    QQmlPropertyMap *value) {
  self->m_extendedAttributes = value;
}

//  reads the data member QDeclarativeContactDetails *
//      QDeclarativePlace::m_contactDetails
extern "C" Q_DECL_EXPORT
QDeclarativeContactDetails *ritual_get_17QDeclarativePlace16m_contactDetails(
    QDeclarativePlace *self) {
  return self->m_contactDetails;
}

//  writes the data member QDeclarativeContactDetails *
//      QDeclarativePlace::m_contactDetails
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace16m_contactDetails(
    QDeclarativePlace *self,
    QDeclarativeContactDetails *value) {
  self->m_contactDetails = value;
}

//  reads the data member QPlace QDeclarativePlace::m_src
extern "C" Q_DECL_EXPORT
QPlace *ritual_get_17QDeclarativePlace5m_src(QDeclarativePlace *self) {
  return &self->m_src;
}

//  writes the data member QPlace QDeclarativePlace::m_src
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace5m_src(
    QDeclarativePlace *self,
    const QPlace *value) {
  self->m_src = *value;
}

//  reads the data member QPlaceReply * QDeclarativePlace::m_reply
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_get_17QDeclarativePlace7m_reply(
    QDeclarativePlace *self) {
  return self->m_reply;
}

//  writes the data member QPlaceReply * QDeclarativePlace::m_reply
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace7m_reply(
    QDeclarativePlace *self,
    QPlaceReply *value) {
  self->m_reply = value;
}

//  reads the data member QDeclarativeGeoServiceProvider *
//      QDeclarativePlace::m_plugin
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_get_17QDeclarativePlace8m_plugin(
    QDeclarativePlace *self) {
  return self->m_plugin;
}

//  writes the data member QDeclarativeGeoServiceProvider *
//      QDeclarativePlace::m_plugin
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace8m_plugin(
    QDeclarativePlace *self,
    QDeclarativeGeoServiceProvider *value) {
  self->m_plugin = value;
}

//  reads the data member bool QDeclarativePlace::m_complete
extern "C" Q_DECL_EXPORT
bool ritual_get_17QDeclarativePlace10m_complete(QDeclarativePlace *self) {
  return self->m_complete;
}

//  writes the data member bool QDeclarativePlace::m_complete
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace10m_complete(
    QDeclarativePlace *self,
    bool value) {
  self->m_complete = value;
}

//  reads the data member QString QDeclarativePlace::m_prevPrimaryPhone
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QDeclarativePlace18m_prevPrimaryPhone(
    QDeclarativePlace *self) {
  return new QString(self->m_prevPrimaryPhone);
}

//  writes the data member QString QDeclarativePlace::m_prevPrimaryPhone
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace18m_prevPrimaryPhone(
    QDeclarativePlace *self,
    const QString *value) {
  self->m_prevPrimaryPhone = *value;
}

//  reads the data member QString QDeclarativePlace::m_prevPrimaryEmail
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QDeclarativePlace18m_prevPrimaryEmail(
    QDeclarativePlace *self) {
  return new QString(self->m_prevPrimaryEmail);
}

//  writes the data member QString QDeclarativePlace::m_prevPrimaryEmail
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace18m_prevPrimaryEmail(
    QDeclarativePlace *self,
    const QString *value) {
  self->m_prevPrimaryEmail = *value;
}

//  reads the data member QString QDeclarativePlace::m_prevPrimaryFax
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QDeclarativePlace16m_prevPrimaryFax(
    QDeclarativePlace *self) {
  return new QString(self->m_prevPrimaryFax);
}

//  writes the data member QString QDeclarativePlace::m_prevPrimaryFax
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace16m_prevPrimaryFax(
    QDeclarativePlace *self,
    const QString *value) {
  self->m_prevPrimaryFax = *value;
}

//  reads the data member QUrl QDeclarativePlace::m_prevPrimaryWebsite
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QDeclarativePlace20m_prevPrimaryWebsite(
    QDeclarativePlace *self) {
  return &self->m_prevPrimaryWebsite;
}

//  writes the data member QUrl QDeclarativePlace::m_prevPrimaryWebsite
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace20m_prevPrimaryWebsite(
    QDeclarativePlace *self,
    const QUrl *value) {
  self->m_prevPrimaryWebsite = *value;
}

//  reads the data member QDeclarativePlace * QDeclarativePlace::m_favorite
extern "C" Q_DECL_EXPORT
QDeclarativePlace *ritual_get_17QDeclarativePlace10m_favorite(
    QDeclarativePlace *self) {
  return self->m_favorite;
}

//  writes the data member QDeclarativePlace * QDeclarativePlace::m_favorite
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace10m_favorite(
    QDeclarativePlace *self,
    QDeclarativePlace *value) {
  self->m_favorite = value;
}

//  reads the data member Status QDeclarativePlace::m_status
extern "C" Q_DECL_EXPORT
QDeclarativePlace::Status ritual_get_17QDeclarativePlace8m_status(
    QDeclarativePlace *self) {
  return self->m_status;
}

//  writes the data member Status QDeclarativePlace::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace8m_status(
    QDeclarativePlace *self,
    QDeclarativePlace::Status value) {
  self->m_status = value;
}

//  reads the data member QString QDeclarativePlace::m_errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QDeclarativePlace13m_errorString(
    QDeclarativePlace *self) {
  return new QString(self->m_errorString);
}

//  writes the data member QString QDeclarativePlace::m_errorString
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace13m_errorString(
    QDeclarativePlace *self,
    const QString *value) {
  self->m_errorString = *value;
}

//  reads the data member QList<QDeclarativeCategory *>
//      QDeclarativePlace::m_categoriesToBeDeleted
extern "C" Q_DECL_EXPORT
QList<QDeclarativeCategory *> *ritual_get_17QDeclarativePlace23m_categoriesToBeDeleted(
    QDeclarativePlace *self) {
  return &self->m_categoriesToBeDeleted;
}

//  writes the data member QList<QDeclarativeCategory *>
//      QDeclarativePlace::m_categoriesToBeDeleted
extern "C" Q_DECL_EXPORT
void ritual_set_17QDeclarativePlace23m_categoriesToBeDeleted(
    QDeclarativePlace *self,
    const QList<QDeclarativeCategory *> *value) {
  self->m_categoriesToBeDeleted = *value;
}

//  QList<QDeclarativePlace *>::QList()
extern "C" Q_DECL_EXPORT
QList<QDeclarativePlace *> *ritual_list_make_QDeclarativePlace_ptr() {
  return new QList<QDeclarativePlace *>();
}

//  void QList<QDeclarativePlace *>::append(const QDeclarativePlace * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDeclarativePlace_ptr(
    QList<QDeclarativePlace *> *self,
    QDeclarativePlace *element) {
  self->append(element);
}

//  qsizetype QList<QDeclarativePlace *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDeclarativePlace_ptr(
    const QList<QDeclarativePlace *> *self) {
  return self->size();
}

//  const QDeclarativePlace * &QList<QDeclarativePlace *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QDeclarativePlace *ritual_list_at_QDeclarativePlace_ptr(
    const QList<QDeclarativePlace *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QDeclarativePlace *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDeclarativePlace_ptr(
    QList<QDeclarativePlace *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QDeclarativePlace *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDeclarativePlace_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QDeclarativePlace *>>());
}

//  the QMetaSequence of QList<QDeclarativePlace *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDeclarativePlace_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDeclarativePlace *>>());
}
