//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qplace_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qplace_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qplacecategory.h>
#include <QtPositioning/qgeolocation.h>
#include <QtLocation/qplaceratings.h>
#include <QtLocation/qplacesupplier.h>
#include <QtCore/qstring.h>
#include <QtLocation/qplaceicon.h>
#include <QtLocation/qplaceattribute.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QMap>
#include <QtCore/QString>
#include <QtCore/QList>
#include <QtLocation/QPlaceContactDetail>

//  A QPlacePrivate that Python can take functions over in. Every QPlacePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQPlacePrivateCall0)(const void *, int *);
typedef bool (*CuteQPlacePrivateCall1)(const void *, int *);
typedef const QList<QPlaceCategory> * (*CuteQPlacePrivateCall2)(const void *, int *);
typedef void (*CuteQPlacePrivateCall3)(const void *, const QList<QPlaceCategory> *, int *);
typedef const QGeoLocation * (*CuteQPlacePrivateCall4)(const void *, int *);
typedef void (*CuteQPlacePrivateCall5)(const void *, const QGeoLocation *, int *);
typedef const QPlaceRatings * (*CuteQPlacePrivateCall6)(const void *, int *);
typedef void (*CuteQPlacePrivateCall7)(const void *, const QPlaceRatings *, int *);
typedef const QPlaceSupplier * (*CuteQPlacePrivateCall8)(const void *, int *);
typedef void (*CuteQPlacePrivateCall9)(const void *, const QPlaceSupplier *, int *);
typedef QString * (*CuteQPlacePrivateCall10)(const void *, int *);
typedef void (*CuteQPlacePrivateCall11)(const void *, const QString *, int *);
typedef QString * (*CuteQPlacePrivateCall12)(const void *, int *);
typedef void (*CuteQPlacePrivateCall13)(const void *, const QString *, int *);
typedef QString * (*CuteQPlacePrivateCall14)(const void *, int *);
typedef void (*CuteQPlacePrivateCall15)(const void *, const QString *, int *);
typedef int (*CuteQPlacePrivateCall16)(const void *, int *);
typedef void (*CuteQPlacePrivateCall17)(const void *, int, int *);
typedef const QPlaceIcon * (*CuteQPlacePrivateCall18)(const void *, int *);
typedef void (*CuteQPlacePrivateCall19)(const void *, const QPlaceIcon *, int *);
typedef bool (*CuteQPlacePrivateCall20)(const void *, int *);
typedef void (*CuteQPlacePrivateCall21)(const void *, bool, int *);
typedef const QMap<QString, QPlaceAttribute> * (*CuteQPlacePrivateCall22)(const void *, int *);
typedef const QPlaceAttribute * (*CuteQPlacePrivateCall23)(const void *, const QString *, int *);
class CuteQPlacePrivate : public QPlacePrivate {
public:
  using QPlacePrivate::QPlacePrivate;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QPlacePrivate5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate7isEmptyEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate10categoriesEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate13setCategoriesERK5QListI14QPlaceCategoryE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate8locationEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate11setLocationERK12QGeoLocation")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate7ratingsEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate10setRatingsERK13QPlaceRatings")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate8supplierEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate11setSupplierERK14QPlaceSupplier")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate4nameEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate7setNameERK7QString")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate7placeIdEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate10setPlaceIdERK7QString")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate11attributionEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate14setAttributionERK7QString")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate10visibilityEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate13setVisibilityEN9QLocation10VisibilityE")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate4iconEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate7setIconERK10QPlaceIcon")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate14detailsFetchedEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QPlacePrivate17setDetailsFetchedEb")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate18extendedAttributesEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QPlacePrivate17extendedAttributeERK7QString")) {
      taken[23] = call;
      return true;
    }
    return false;
  }

  //  QPlacePrivate *QPlacePrivate::clone()
  QPlacePrivate *clone() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall0 cuteCall = reinterpret_cast<CuteQPlacePrivateCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlacePrivate *>(cuteGiven);
    }
    return nullptr;
  }

  //  bool QPlacePrivate::isEmpty() const
  bool isEmpty() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall1 cuteCall = reinterpret_cast<CuteQPlacePrivateCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlacePrivate::isEmpty();
  }

  //  QList<QPlaceCategory> QPlacePrivate::categories() const
  QList<QPlaceCategory> categories() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall2 cuteCall = reinterpret_cast<CuteQPlacePrivateCall2>(taken[2]);
      const QList<QPlaceCategory> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QPlaceCategory>();
  }

  //  void QPlacePrivate::setCategories(const QList<QPlaceCategory>
  //      &categories)
  void setCategories(const QList<QPlaceCategory> &categories) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall3 cuteCall = reinterpret_cast<CuteQPlacePrivateCall3>(taken[3]);
      cuteCall(this, &categories, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QGeoLocation QPlacePrivate::location() const
  QGeoLocation location() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall4 cuteCall = reinterpret_cast<CuteQPlacePrivateCall4>(taken[4]);
      const QGeoLocation * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QGeoLocation();
  }

  //  void QPlacePrivate::setLocation(const QGeoLocation &location)
  void setLocation(const QGeoLocation &location) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall5 cuteCall = reinterpret_cast<CuteQPlacePrivateCall5>(taken[5]);
      cuteCall(this, &location, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QPlaceRatings QPlacePrivate::ratings() const
  QPlaceRatings ratings() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall6 cuteCall = reinterpret_cast<CuteQPlacePrivateCall6>(taken[6]);
      const QPlaceRatings * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceRatings();
  }

  //  void QPlacePrivate::setRatings(const QPlaceRatings &ratings)
  void setRatings(const QPlaceRatings &ratings) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall7 cuteCall = reinterpret_cast<CuteQPlacePrivateCall7>(taken[7]);
      cuteCall(this, &ratings, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QPlaceSupplier QPlacePrivate::supplier() const
  QPlaceSupplier supplier() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall8 cuteCall = reinterpret_cast<CuteQPlacePrivateCall8>(taken[8]);
      const QPlaceSupplier * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceSupplier();
  }

  //  void QPlacePrivate::setSupplier(const QPlaceSupplier &supplier)
  void setSupplier(const QPlaceSupplier &supplier) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall9 cuteCall = reinterpret_cast<CuteQPlacePrivateCall9>(taken[9]);
      cuteCall(this, &supplier, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QPlacePrivate::name() const
  QString name() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall10 cuteCall = reinterpret_cast<CuteQPlacePrivateCall10>(taken[10]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QPlacePrivate::setName(const QString &name)
  void setName(const QString &name) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall11 cuteCall = reinterpret_cast<CuteQPlacePrivateCall11>(taken[11]);
      cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QPlacePrivate::placeId() const
  QString placeId() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall12 cuteCall = reinterpret_cast<CuteQPlacePrivateCall12>(taken[12]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QPlacePrivate::setPlaceId(const QString &placeIdentifier)
  void setPlaceId(const QString &placeIdentifier) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall13 cuteCall = reinterpret_cast<CuteQPlacePrivateCall13>(taken[13]);
      cuteCall(this, &placeIdentifier, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QString QPlacePrivate::attribution() const
  QString attribution() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall14 cuteCall = reinterpret_cast<CuteQPlacePrivateCall14>(taken[14]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  void QPlacePrivate::setAttribution(const QString &attribution)
  void setAttribution(const QString &attribution) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall15 cuteCall = reinterpret_cast<CuteQPlacePrivateCall15>(taken[15]);
      cuteCall(this, &attribution, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QLocation::Visibility QPlacePrivate::visibility() const
  QLocation::Visibility visibility() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall16 cuteCall = reinterpret_cast<CuteQPlacePrivateCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QLocation::Visibility>(cuteGiven);
    }
    return QLocation::Visibility();
  }

  //  void QPlacePrivate::setVisibility(QLocation::Visibility visibility)
  void setVisibility(QLocation::Visibility visibility) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall17 cuteCall = reinterpret_cast<CuteQPlacePrivateCall17>(taken[17]);
      cuteCall(this, static_cast<int>(visibility), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QPlaceIcon QPlacePrivate::icon() const
  QPlaceIcon icon() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall18 cuteCall = reinterpret_cast<CuteQPlacePrivateCall18>(taken[18]);
      const QPlaceIcon * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceIcon();
  }

  //  void QPlacePrivate::setIcon(const QPlaceIcon &icon)
  void setIcon(const QPlaceIcon &icon) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall19 cuteCall = reinterpret_cast<CuteQPlacePrivateCall19>(taken[19]);
      cuteCall(this, &icon, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QPlacePrivate::detailsFetched() const
  bool detailsFetched() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall20 cuteCall = reinterpret_cast<CuteQPlacePrivateCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QPlacePrivate::setDetailsFetched(bool fetched)
  void setDetailsFetched(bool fetched) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall21 cuteCall = reinterpret_cast<CuteQPlacePrivateCall21>(taken[21]);
      cuteCall(this, fetched, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QMap<QString, QPlaceAttribute> QPlacePrivate::extendedAttributes()
  //      const
  QMap<QString, QPlaceAttribute> extendedAttributes() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall22 cuteCall = reinterpret_cast<CuteQPlacePrivateCall22>(taken[22]);
      const QMap<QString, QPlaceAttribute> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMap<QString, QPlaceAttribute>();
  }

  //  QPlaceAttribute QPlacePrivate::extendedAttribute(const QString
  //      &attributeType) const
  QPlaceAttribute extendedAttribute(
      const QString &attributeType) const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQPlacePrivateCall23 cuteCall = reinterpret_cast<CuteQPlacePrivateCall23>(taken[23]);
      const QPlaceAttribute * cuteGiven = cuteCall(this, &attributeType, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlacePrivate::extendedAttribute(attributeType);
  }
};

//  QPlacePrivate::~QPlacePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivateD1Ev(QPlacePrivate *self) {
  delete self;
}

//  QPlacePrivate *QPlacePrivate::clone()
extern "C" Q_DECL_EXPORT
QPlacePrivate *ritual_ZN13QPlacePrivate5cloneEv(QPlacePrivate *self) {
  return self->clone();
}

//  bool QPlacePrivate::operator==(const QPlacePrivate &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPlacePrivateeqERKS_(
    const QPlacePrivate *self,
    const QPlacePrivate *other) {
  return self->operator==(*other);
}

//  bool QPlacePrivate::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPlacePrivate7isEmptyEv(const QPlacePrivate *self) {
  return self->isEmpty();
}

//  QList<QPlaceCategory> QPlacePrivate::categories() const
extern "C" Q_DECL_EXPORT
QList<QPlaceCategory> *ritual_ZNK13QPlacePrivate10categoriesEv(
    const QPlacePrivate *self) {
  return new QList<QPlaceCategory>(self->categories());
}

//  void QPlacePrivate::setCategories(const QList<QPlaceCategory>
//      &categories)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate13setCategoriesERK5QListI14QPlaceCategoryE(
    QPlacePrivate *self,
    const QList<QPlaceCategory> *categories) {
  self->setCategories(*categories);
}

//  QGeoLocation QPlacePrivate::location() const
extern "C" Q_DECL_EXPORT
QGeoLocation *ritual_ZNK13QPlacePrivate8locationEv(
    const QPlacePrivate *self) {
  return new QGeoLocation(self->location());
}

//  void QPlacePrivate::setLocation(const QGeoLocation &location)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate11setLocationERK12QGeoLocation(
    QPlacePrivate *self,
    const QGeoLocation *location) {
  self->setLocation(*location);
}

//  QPlaceRatings QPlacePrivate::ratings() const
extern "C" Q_DECL_EXPORT
QPlaceRatings *ritual_ZNK13QPlacePrivate7ratingsEv(
    const QPlacePrivate *self) {
  return new QPlaceRatings(self->ratings());
}

//  void QPlacePrivate::setRatings(const QPlaceRatings &ratings)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate10setRatingsERK13QPlaceRatings(
    QPlacePrivate *self,
    const QPlaceRatings *ratings) {
  self->setRatings(*ratings);
}

//  QPlaceSupplier QPlacePrivate::supplier() const
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_ZNK13QPlacePrivate8supplierEv(
    const QPlacePrivate *self) {
  return new QPlaceSupplier(self->supplier());
}

//  void QPlacePrivate::setSupplier(const QPlaceSupplier &supplier)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate11setSupplierERK14QPlaceSupplier(
    QPlacePrivate *self,
    const QPlaceSupplier *supplier) {
  self->setSupplier(*supplier);
}

//  QString QPlacePrivate::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QPlacePrivate4nameEv(const QPlacePrivate *self) {
  return new QString(self->name());
}

//  void QPlacePrivate::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate7setNameERK7QString(
    QPlacePrivate *self,
    const QString *name) {
  self->setName(*name);
}

//  QString QPlacePrivate::placeId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QPlacePrivate7placeIdEv(const QPlacePrivate *self) {
  return new QString(self->placeId());
}

//  void QPlacePrivate::setPlaceId(const QString &placeIdentifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate10setPlaceIdERK7QString(
    QPlacePrivate *self,
    const QString *placeIdentifier) {
  self->setPlaceId(*placeIdentifier);
}

//  QString QPlacePrivate::attribution() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QPlacePrivate11attributionEv(
    const QPlacePrivate *self) {
  return new QString(self->attribution());
}

//  void QPlacePrivate::setAttribution(const QString &attribution)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate14setAttributionERK7QString(
    QPlacePrivate *self,
    const QString *attribution) {
  self->setAttribution(*attribution);
}

//  QLocation::Visibility QPlacePrivate::visibility() const
extern "C" Q_DECL_EXPORT
QLocation::Visibility ritual_ZNK13QPlacePrivate10visibilityEv(
    const QPlacePrivate *self) {
  return self->visibility();
}

//  void QPlacePrivate::setVisibility(QLocation::Visibility visibility)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate13setVisibilityEN9QLocation10VisibilityE(
    QPlacePrivate *self,
    QLocation::Visibility visibility) {
  self->setVisibility(visibility);
}

//  QPlaceIcon QPlacePrivate::icon() const
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZNK13QPlacePrivate4iconEv(const QPlacePrivate *self) {
  return new QPlaceIcon(self->icon());
}

//  void QPlacePrivate::setIcon(const QPlaceIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate7setIconERK10QPlaceIcon(
    QPlacePrivate *self,
    const QPlaceIcon *icon) {
  self->setIcon(*icon);
}

//  bool QPlacePrivate::detailsFetched() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QPlacePrivate14detailsFetchedEv(const QPlacePrivate *self) {
  return self->detailsFetched();
}

//  void QPlacePrivate::setDetailsFetched(bool fetched)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QPlacePrivate17setDetailsFetchedEb(
    QPlacePrivate *self,
    bool fetched) {
  self->setDetailsFetched(fetched);
}

//  QMap<QString, QPlaceAttribute> QPlacePrivate::extendedAttributes() const
extern "C" Q_DECL_EXPORT
QMap<QString, QPlaceAttribute> *ritual_ZNK13QPlacePrivate18extendedAttributesEv(
    const QPlacePrivate *self) {
  return new QMap<QString, QPlaceAttribute>(self->extendedAttributes());
}

//  QMap<QString, QPlaceAttribute> &QPlacePrivate::extendedAttributes()
extern "C" Q_DECL_EXPORT
QMap<QString, QPlaceAttribute> *ritual_ZN13QPlacePrivate18extendedAttributesEv(
    QPlacePrivate *self) {
  return &(self->extendedAttributes());
}

//  QMap<QString, QList<QPlaceContactDetail>> QPlacePrivate::contacts() const
extern "C" Q_DECL_EXPORT
QMap<QString, QList<QPlaceContactDetail>> *ritual_ZNK13QPlacePrivate8contactsEv(
    const QPlacePrivate *self) {
  return new QMap<QString, QList<QPlaceContactDetail>>(self->contacts());
}

//  QMap<QString, QList<QPlaceContactDetail>> &QPlacePrivate::contacts()
extern "C" Q_DECL_EXPORT
QMap<QString, QList<QPlaceContactDetail>> *ritual_ZN13QPlacePrivate8contactsEv(
    QPlacePrivate *self) {
  return &(self->contacts());
}

//  QPlaceAttribute QPlacePrivate::extendedAttribute(const QString
//      &attributeType) const
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_ZNK13QPlacePrivate17extendedAttributeERK7QString(
    const QPlacePrivate *self,
    const QString *attributeType) {
  return new QPlaceAttribute(self->extendedAttribute(*attributeType));
}

//  a Python function taken by a CuteQPlacePrivate, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlacePrivate(
    QPlacePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlacePrivate *>(self)->take(key, call);
}

//  bool QPlacePrivate::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QPlacePrivate7isEmptyEv(const QPlacePrivate *self) {
  return self->QPlacePrivate::isEmpty();
}

//  QPlaceAttribute QPlacePrivate::extendedAttribute(const QString
//      &attributeType) const
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_own_ZNK13QPlacePrivate17extendedAttributeERK7QString(
    const QPlacePrivate *self,
    const QString *attributeType) {
  return new QPlaceAttribute(
      self->QPlacePrivate::extendedAttribute(
          *attributeType));
}

//  a QMap<QString, QList<QPlaceContactDetail>> a ritual of QPlacePrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlacePrivate__QMap_QString_QList_QPlaceContactDetail(
    QMap<QString, QList<QPlaceContactDetail>> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/qplacecontent.h>

//  reads the data member QMap<QPlaceContent::Type, int>
//      QPlacePrivate::m_contentCounts
extern "C" Q_DECL_EXPORT
QMap<QPlaceContent::Type, int> *ritual_get_13QPlacePrivate15m_contentCounts(
    QPlacePrivate *self) {
  return &self->m_contentCounts;
}

//  writes the data member QMap<QPlaceContent::Type, int>
//      QPlacePrivate::m_contentCounts
extern "C" Q_DECL_EXPORT
void ritual_set_13QPlacePrivate15m_contentCounts(
    QPlacePrivate *self,
    const QMap<QPlaceContent::Type, int> *value) {
  self->m_contentCounts = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlacePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlacePrivate() {
  return new QMetaType(QMetaType::fromType<QPlacePrivate>());
}
