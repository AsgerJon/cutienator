//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplacemanagerengine.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplacemanagerengine.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtLocation/qplacecontentrequest.h>
#include <QtLocation/qplacesearchrequest.h>
#include <QtLocation/qplace.h>
#include <QtLocation/qplacecategory.h>
#include <QtCore/qlocale.h>
#include <QtLocation/qplaceicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qurl.h>
#include <QtLocation/qplacematchrequest.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QPlaceManagerEngine that Python can take functions over in. Every QPlaceManagerEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQPlaceManagerEngineCall0)(const void *, const QString *, int *);
typedef void * (*CuteQPlaceManagerEngineCall1)(const void *, const QPlaceContentRequest *, int *);
typedef void * (*CuteQPlaceManagerEngineCall2)(const void *, const QPlaceSearchRequest *, int *);
typedef void * (*CuteQPlaceManagerEngineCall3)(const void *, const QPlaceSearchRequest *, int *);
typedef void * (*CuteQPlaceManagerEngineCall4)(const void *, const QPlace *, int *);
typedef void * (*CuteQPlaceManagerEngineCall5)(const void *, const QString *, int *);
typedef void * (*CuteQPlaceManagerEngineCall6)(const void *, const QPlaceCategory *, const QString *, int *);
typedef void * (*CuteQPlaceManagerEngineCall7)(const void *, const QString *, int *);
typedef void * (*CuteQPlaceManagerEngineCall8)(const void *, int *);
typedef QString * (*CuteQPlaceManagerEngineCall9)(const void *, const QString *, int *);
typedef const QList<QString> * (*CuteQPlaceManagerEngineCall10)(const void *, const QString *, int *);
typedef const QPlaceCategory * (*CuteQPlaceManagerEngineCall11)(const void *, const QString *, int *);
typedef const QList<QPlaceCategory> * (*CuteQPlaceManagerEngineCall12)(const void *, const QString *, int *);
typedef const QList<QLocale> * (*CuteQPlaceManagerEngineCall13)(const void *, int *);
typedef void (*CuteQPlaceManagerEngineCall14)(const void *, const QList<QLocale> *, int *);
typedef const QUrl * (*CuteQPlaceManagerEngineCall15)(const void *, const QPlaceIcon *, const QSize *, int *);
typedef const QPlace * (*CuteQPlaceManagerEngineCall16)(const void *, const QPlace *, int *);
typedef void * (*CuteQPlaceManagerEngineCall17)(const void *, const QPlaceMatchRequest *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlaceManagerEngineCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlaceManagerEngineCall19)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceManagerEngineCall20)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceManagerEngineCall21)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceManagerEngineCall22)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceManagerEngineCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlaceManagerEngineCall24)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlaceManagerEngine : public QPlaceManagerEngine {
public:
  using QPlaceManagerEngine::QPlaceManagerEngine;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine15getPlaceDetailsERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine15getPlaceContentERK20QPlaceContentRequest")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine6searchERK19QPlaceSearchRequest")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine17searchSuggestionsERK19QPlaceSearchRequest")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine9savePlaceERK6QPlace")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine11removePlaceERK7QString")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine12saveCategoryERK14QPlaceCategoryRK7QString")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine14removeCategoryERK7QString")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine20initializeCategoriesEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QPlaceManagerEngine16parentCategoryIdERK7QString")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QPlaceManagerEngine16childCategoryIdsERK7QString")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QPlaceManagerEngine8categoryERK7QString")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QPlaceManagerEngine15childCategoriesERK7QString")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QPlaceManagerEngine7localesEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine10setLocalesERK5QListI7QLocaleE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QPlaceManagerEngine16constructIconUrlERK10QPlaceIconRK5QSize")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QPlaceManagerEngine15compatiblePlaceERK6QPlace")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPlaceManagerEngine14matchingPlacesERK18QPlaceMatchRequest")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QPlaceDetailsReply *QPlaceManagerEngine::getPlaceDetails(const
  //      QString &placeId)
  QPlaceDetailsReply *getPlaceDetails(const QString &placeId) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall0 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &placeId, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceDetailsReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::getPlaceDetails(placeId);
  }

  //  QPlaceContentReply *QPlaceManagerEngine::getPlaceContent(const
  //      QPlaceContentRequest &request)
  QPlaceContentReply *getPlaceContent(
      const QPlaceContentRequest &request) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall1 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &request, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceContentReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::getPlaceContent(request);
  }

  //  QPlaceSearchReply *QPlaceManagerEngine::search(const
  //      QPlaceSearchRequest &request)
  QPlaceSearchReply *search(const QPlaceSearchRequest &request) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall2 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &request, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceSearchReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::search(request);
  }

  //  QPlaceSearchSuggestionReply
  //      *QPlaceManagerEngine::searchSuggestions(const QPlaceSearchRequest
  //      &request)
  QPlaceSearchSuggestionReply *searchSuggestions(
      const QPlaceSearchRequest &request) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall3 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &request, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceSearchSuggestionReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::searchSuggestions(request);
  }

  //  QPlaceIdReply *QPlaceManagerEngine::savePlace(const QPlace &place)
  QPlaceIdReply *savePlace(const QPlace &place) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall4 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &place, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceIdReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::savePlace(place);
  }

  //  QPlaceIdReply *QPlaceManagerEngine::removePlace(const QString
  //      &placeId)
  QPlaceIdReply *removePlace(const QString &placeId) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall5 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &placeId, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceIdReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::removePlace(placeId);
  }

  //  QPlaceIdReply *QPlaceManagerEngine::saveCategory(const QPlaceCategory
  //      &category, const QString &parentId)
  QPlaceIdReply *saveCategory(
      const QPlaceCategory &category,
      const QString &parentId) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall6 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, &category, &parentId, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceIdReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::saveCategory(category, parentId);
  }

  //  QPlaceIdReply *QPlaceManagerEngine::removeCategory(const QString
  //      &categoryId)
  QPlaceIdReply *removeCategory(const QString &categoryId) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall7 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &categoryId, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceIdReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::removeCategory(categoryId);
  }

  //  QPlaceReply *QPlaceManagerEngine::initializeCategories()
  QPlaceReply *initializeCategories() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall8 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::initializeCategories();
  }

  //  QString QPlaceManagerEngine::parentCategoryId(const QString
  //      &categoryId) const
  QString parentCategoryId(const QString &categoryId) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall9 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall9>(taken[9]);
      QString * cuteGiven = cuteCall(this, &categoryId, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QPlaceManagerEngine::parentCategoryId(categoryId);
  }

  //  QStringList QPlaceManagerEngine::childCategoryIds(const QString
  //      &categoryId) const
  QStringList childCategoryIds(const QString &categoryId) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall10 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall10>(taken[10]);
      const QList<QString> * cuteGiven = cuteCall(this, &categoryId, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceManagerEngine::childCategoryIds(categoryId);
  }

  //  QPlaceCategory QPlaceManagerEngine::category(const QString
  //      &categoryId) const
  QPlaceCategory category(const QString &categoryId) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall11 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall11>(taken[11]);
      const QPlaceCategory * cuteGiven = cuteCall(this, &categoryId, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceManagerEngine::category(categoryId);
  }

  //  QList<QPlaceCategory> QPlaceManagerEngine::childCategories(const
  //      QString &parentId) const
  QList<QPlaceCategory> childCategories(
      const QString &parentId) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall12 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall12>(taken[12]);
      const QList<QPlaceCategory> * cuteGiven = cuteCall(this, &parentId, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceManagerEngine::childCategories(parentId);
  }

  //  QList<QLocale> QPlaceManagerEngine::locales() const
  QList<QLocale> locales() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall13 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall13>(taken[13]);
      const QList<QLocale> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceManagerEngine::locales();
  }

  //  void QPlaceManagerEngine::setLocales(const QList<QLocale> &locales)
  void setLocales(const QList<QLocale> &locales) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall14 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall14>(taken[14]);
      cuteCall(this, &locales, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlaceManagerEngine::setLocales(locales);
  }

  //  QUrl QPlaceManagerEngine::constructIconUrl(const QPlaceIcon &icon,
  //      const QSize &size) const
  QUrl constructIconUrl(
      const QPlaceIcon &icon,
      const QSize &size) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall15 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall15>(taken[15]);
      const QUrl * cuteGiven = cuteCall(this, &icon, &size, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceManagerEngine::constructIconUrl(icon, size);
  }

  //  QPlace QPlaceManagerEngine::compatiblePlace(const QPlace &original)
  //      const
  QPlace compatiblePlace(const QPlace &original) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall16 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall16>(taken[16]);
      const QPlace * cuteGiven = cuteCall(this, &original, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlaceManagerEngine::compatiblePlace(original);
  }

  //  QPlaceMatchReply *QPlaceManagerEngine::matchingPlaces(const
  //      QPlaceMatchRequest &request)
  QPlaceMatchReply *matchingPlaces(
      const QPlaceMatchRequest &request) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall17 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &request, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceMatchReply *>(cuteGiven);
    }
    return QPlaceManagerEngine::matchingPlaces(request);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall18 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall19 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall20 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall21 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall22 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall23 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall23>(taken[23]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQPlaceManagerEngineCall24 cuteCall = reinterpret_cast<CuteQPlaceManagerEngineCall24>(taken[24]);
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
    return cuteClassMeta ? cuteClassMeta : QPlaceManagerEngine::metaObject();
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
    return QPlaceManagerEngine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlaceManagerEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QPlaceManagerEngine10metaObjectEv(
    const QPlaceManagerEngine *self) {
  return self->metaObject();
}

//  void *QPlaceManagerEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QPlaceManagerEngine11qt_metacastEPKc(
    QPlaceManagerEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlaceManagerEngine::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QPlaceManagerEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlaceManagerEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlaceManagerEngine::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QPlaceManagerEngine2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlaceManagerEngine::tr(s, c, n));
}

//  QPlaceManagerEngine::QPlaceManagerEngine(const QVariantMap &parameters,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QPlaceManagerEngine *ritual_ZN19QPlaceManagerEngineC1ERK4QMapI7QString8QVariantEP7QObject(
    const QMap<QString, QVariant> *parameters,
    QObject *parent) {
  return new CuteQPlaceManagerEngine(*parameters, parent);
}

//  QPlaceManagerEngine::~QPlaceManagerEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngineD1Ev(QPlaceManagerEngine *self) {
  delete self;
}

//  QString QPlaceManagerEngine::managerName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QPlaceManagerEngine11managerNameEv(
    const QPlaceManagerEngine *self) {
  return new QString(self->managerName());
}

//  int QPlaceManagerEngine::managerVersion() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QPlaceManagerEngine14managerVersionEv(
    const QPlaceManagerEngine *self) {
  return self->managerVersion();
}

//  QPlaceDetailsReply *QPlaceManagerEngine::getPlaceDetails(const QString
//      &placeId)
extern "C" Q_DECL_EXPORT
QPlaceDetailsReply *ritual_ZN19QPlaceManagerEngine15getPlaceDetailsERK7QString(
    QPlaceManagerEngine *self,
    const QString *placeId) {
  return self->getPlaceDetails(*placeId);
}

//  QPlaceContentReply *QPlaceManagerEngine::getPlaceContent(const
//      QPlaceContentRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceContentReply *ritual_ZN19QPlaceManagerEngine15getPlaceContentERK20QPlaceContentRequest(
    QPlaceManagerEngine *self,
    const QPlaceContentRequest *request) {
  return self->getPlaceContent(*request);
}

//  QPlaceSearchReply *QPlaceManagerEngine::search(const QPlaceSearchRequest
//      &request)
extern "C" Q_DECL_EXPORT
QPlaceSearchReply *ritual_ZN19QPlaceManagerEngine6searchERK19QPlaceSearchRequest(
    QPlaceManagerEngine *self,
    const QPlaceSearchRequest *request) {
  return self->search(*request);
}

//  QPlaceSearchSuggestionReply *QPlaceManagerEngine::searchSuggestions(const
//      QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceSearchSuggestionReply *ritual_ZN19QPlaceManagerEngine17searchSuggestionsERK19QPlaceSearchRequest(
    QPlaceManagerEngine *self,
    const QPlaceSearchRequest *request) {
  return self->searchSuggestions(*request);
}

//  QPlaceIdReply *QPlaceManagerEngine::savePlace(const QPlace &place)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_ZN19QPlaceManagerEngine9savePlaceERK6QPlace(
    QPlaceManagerEngine *self,
    const QPlace *place) {
  return self->savePlace(*place);
}

//  QPlaceIdReply *QPlaceManagerEngine::removePlace(const QString &placeId)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_ZN19QPlaceManagerEngine11removePlaceERK7QString(
    QPlaceManagerEngine *self,
    const QString *placeId) {
  return self->removePlace(*placeId);
}

//  QPlaceIdReply *QPlaceManagerEngine::saveCategory(const QPlaceCategory
//      &category, const QString &parentId)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_ZN19QPlaceManagerEngine12saveCategoryERK14QPlaceCategoryRK7QString(
    QPlaceManagerEngine *self,
    const QPlaceCategory *category,
    const QString *parentId) {
  return self->saveCategory(*category, *parentId);
}

//  QPlaceIdReply *QPlaceManagerEngine::removeCategory(const QString
//      &categoryId)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_ZN19QPlaceManagerEngine14removeCategoryERK7QString(
    QPlaceManagerEngine *self,
    const QString *categoryId) {
  return self->removeCategory(*categoryId);
}

//  QPlaceReply *QPlaceManagerEngine::initializeCategories()
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_ZN19QPlaceManagerEngine20initializeCategoriesEv(
    QPlaceManagerEngine *self) {
  return self->initializeCategories();
}

//  QString QPlaceManagerEngine::parentCategoryId(const QString &categoryId)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QPlaceManagerEngine16parentCategoryIdERK7QString(
    const QPlaceManagerEngine *self,
    const QString *categoryId) {
  return new QString(self->parentCategoryId(*categoryId));
}

//  QStringList QPlaceManagerEngine::childCategoryIds(const QString
//      &categoryId) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QPlaceManagerEngine16childCategoryIdsERK7QString(
    const QPlaceManagerEngine *self,
    const QString *categoryId) {
  return new QList<QString>(self->childCategoryIds(*categoryId));
}

//  QPlaceCategory QPlaceManagerEngine::category(const QString &categoryId)
//      const
extern "C" Q_DECL_EXPORT
QPlaceCategory *ritual_ZNK19QPlaceManagerEngine8categoryERK7QString(
    const QPlaceManagerEngine *self,
    const QString *categoryId) {
  return new QPlaceCategory(self->category(*categoryId));
}

//  QList<QPlaceCategory> QPlaceManagerEngine::childCategories(const QString
//      &parentId) const
extern "C" Q_DECL_EXPORT
QList<QPlaceCategory> *ritual_ZNK19QPlaceManagerEngine15childCategoriesERK7QString(
    const QPlaceManagerEngine *self,
    const QString *parentId) {
  return new QList<QPlaceCategory>(self->childCategories(*parentId));
}

//  QList<QLocale> QPlaceManagerEngine::locales() const
extern "C" Q_DECL_EXPORT
QList<QLocale> *ritual_ZNK19QPlaceManagerEngine7localesEv(
    const QPlaceManagerEngine *self) {
  return new QList<QLocale>(self->locales());
}

//  void QPlaceManagerEngine::setLocales(const QList<QLocale> &locales)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine10setLocalesERK5QListI7QLocaleE(
    QPlaceManagerEngine *self,
    const QList<QLocale> *locales) {
  self->setLocales(*locales);
}

//  QUrl QPlaceManagerEngine::constructIconUrl(const QPlaceIcon &icon, const
//      QSize &size) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK19QPlaceManagerEngine16constructIconUrlERK10QPlaceIconRK5QSize(
    const QPlaceManagerEngine *self,
    const QPlaceIcon *icon,
    const QSize *size) {
  return new QUrl(self->constructIconUrl(*icon, *size));
}

//  QPlace QPlaceManagerEngine::compatiblePlace(const QPlace &original) const
extern "C" Q_DECL_EXPORT
QPlace *ritual_ZNK19QPlaceManagerEngine15compatiblePlaceERK6QPlace(
    const QPlaceManagerEngine *self,
    const QPlace *original) {
  return new QPlace(self->compatiblePlace(*original));
}

//  QPlaceMatchReply *QPlaceManagerEngine::matchingPlaces(const
//      QPlaceMatchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceMatchReply *ritual_ZN19QPlaceManagerEngine14matchingPlacesERK18QPlaceMatchRequest(
    QPlaceManagerEngine *self,
    const QPlaceMatchRequest *request) {
  return self->matchingPlaces(*request);
}

//  void QPlaceManagerEngine::finished(QPlaceReply *reply)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine8finishedEP11QPlaceReply(
    QPlaceManagerEngine *self,
    QPlaceReply *reply) {
  self->finished(reply);
}

//  void QPlaceManagerEngine::errorOccurred(QPlaceReply *a0,
//      QPlaceReply::Error error, const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine13errorOccurredEP11QPlaceReplyNS0_5ErrorERK7QString(
    QPlaceManagerEngine *self,
    QPlaceReply *a0,
    QPlaceReply::Error error,
    const QString *errorString) {
  self->errorOccurred(a0, error, *errorString);
}

//  void QPlaceManagerEngine::placeAdded(const QString &placeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine10placeAddedERK7QString(
    QPlaceManagerEngine *self,
    const QString *placeId) {
  self->placeAdded(*placeId);
}

//  void QPlaceManagerEngine::placeUpdated(const QString &placeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine12placeUpdatedERK7QString(
    QPlaceManagerEngine *self,
    const QString *placeId) {
  self->placeUpdated(*placeId);
}

//  void QPlaceManagerEngine::placeRemoved(const QString &placeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine12placeRemovedERK7QString(
    QPlaceManagerEngine *self,
    const QString *placeId) {
  self->placeRemoved(*placeId);
}

//  void QPlaceManagerEngine::categoryAdded(const QPlaceCategory &category,
//      const QString &parentCategoryId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine13categoryAddedERK14QPlaceCategoryRK7QString(
    QPlaceManagerEngine *self,
    const QPlaceCategory *category,
    const QString *parentCategoryId) {
  self->categoryAdded(*category, *parentCategoryId);
}

//  void QPlaceManagerEngine::categoryUpdated(const QPlaceCategory &category,
//      const QString &parentCategoryId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine15categoryUpdatedERK14QPlaceCategoryRK7QString(
    QPlaceManagerEngine *self,
    const QPlaceCategory *category,
    const QString *parentCategoryId) {
  self->categoryUpdated(*category, *parentCategoryId);
}

//  void QPlaceManagerEngine::categoryRemoved(const QString &categoryId,
//      const QString &parentCategoryId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine15categoryRemovedERK7QStringS2_(
    QPlaceManagerEngine *self,
    const QString *categoryId,
    const QString *parentCategoryId) {
  self->categoryRemoved(*categoryId, *parentCategoryId);
}

//  void QPlaceManagerEngine::dataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine11dataChangedEv(
    QPlaceManagerEngine *self) {
  self->dataChanged();
}

//  QPlaceManager *QPlaceManagerEngine::manager() const
extern "C" Q_DECL_EXPORT
QPlaceManager *ritual_ZNK19QPlaceManagerEngine7managerEv(
    const QPlaceManagerEngine *self) {
  return self->manager();
}

//  void QPlaceManagerEngine::setManagerName(const QString &managerName)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine14setManagerNameERK7QString(
    QPlaceManagerEngine *self,
    const QString *managerName) {
  self->setManagerName(*managerName);
}

//  void QPlaceManagerEngine::setManagerVersion(int managerVersion)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QPlaceManagerEngine17setManagerVersionEi(
    QPlaceManagerEngine *self,
    int managerVersion) {
  self->setManagerVersion(managerVersion);
}

//  a Python function taken by a CuteQPlaceManagerEngine, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlaceManagerEngine(
    QPlaceManagerEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlaceManagerEngine *>(self)->take(key, call);
}

//  the method list moc wrote for QPlaceManagerEngine, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlaceManagerEngine() {
  return &QPlaceManagerEngine::staticMetaObject;
}

//  QPlaceDetailsReply *QPlaceManagerEngine::getPlaceDetails(const QString
//      &placeId)
extern "C" Q_DECL_EXPORT
QPlaceDetailsReply *ritual_own_ZN19QPlaceManagerEngine15getPlaceDetailsERK7QString(
    QPlaceManagerEngine *self,
    const QString *placeId) {
  return self->QPlaceManagerEngine::getPlaceDetails(*placeId);
}

//  QPlaceContentReply *QPlaceManagerEngine::getPlaceContent(const
//      QPlaceContentRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceContentReply *ritual_own_ZN19QPlaceManagerEngine15getPlaceContentERK20QPlaceContentRequest(
    QPlaceManagerEngine *self,
    const QPlaceContentRequest *request) {
  return self->QPlaceManagerEngine::getPlaceContent(*request);
}

//  QPlaceSearchReply *QPlaceManagerEngine::search(const QPlaceSearchRequest
//      &request)
extern "C" Q_DECL_EXPORT
QPlaceSearchReply *ritual_own_ZN19QPlaceManagerEngine6searchERK19QPlaceSearchRequest(
    QPlaceManagerEngine *self,
    const QPlaceSearchRequest *request) {
  return self->QPlaceManagerEngine::search(*request);
}

//  QPlaceSearchSuggestionReply *QPlaceManagerEngine::searchSuggestions(const
//      QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceSearchSuggestionReply *ritual_own_ZN19QPlaceManagerEngine17searchSuggestionsERK19QPlaceSearchRequest(
    QPlaceManagerEngine *self,
    const QPlaceSearchRequest *request) {
  return self->QPlaceManagerEngine::searchSuggestions(*request);
}

//  QPlaceIdReply *QPlaceManagerEngine::savePlace(const QPlace &place)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_own_ZN19QPlaceManagerEngine9savePlaceERK6QPlace(
    QPlaceManagerEngine *self,
    const QPlace *place) {
  return self->QPlaceManagerEngine::savePlace(*place);
}

//  QPlaceIdReply *QPlaceManagerEngine::removePlace(const QString &placeId)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_own_ZN19QPlaceManagerEngine11removePlaceERK7QString(
    QPlaceManagerEngine *self,
    const QString *placeId) {
  return self->QPlaceManagerEngine::removePlace(*placeId);
}

//  QPlaceIdReply *QPlaceManagerEngine::saveCategory(const QPlaceCategory
//      &category, const QString &parentId)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_own_ZN19QPlaceManagerEngine12saveCategoryERK14QPlaceCategoryRK7QString(
    QPlaceManagerEngine *self,
    const QPlaceCategory *category,
    const QString *parentId) {
  return self->QPlaceManagerEngine::saveCategory(*category, *parentId);
}

//  QPlaceIdReply *QPlaceManagerEngine::removeCategory(const QString
//      &categoryId)
extern "C" Q_DECL_EXPORT
QPlaceIdReply *ritual_own_ZN19QPlaceManagerEngine14removeCategoryERK7QString(
    QPlaceManagerEngine *self,
    const QString *categoryId) {
  return self->QPlaceManagerEngine::removeCategory(*categoryId);
}

//  QPlaceReply *QPlaceManagerEngine::initializeCategories()
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_own_ZN19QPlaceManagerEngine20initializeCategoriesEv(
    QPlaceManagerEngine *self) {
  return self->QPlaceManagerEngine::initializeCategories();
}

//  QString QPlaceManagerEngine::parentCategoryId(const QString &categoryId)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK19QPlaceManagerEngine16parentCategoryIdERK7QString(
    const QPlaceManagerEngine *self,
    const QString *categoryId) {
  return new QString(
      self->QPlaceManagerEngine::parentCategoryId(
          *categoryId));
}

//  QPlaceCategory QPlaceManagerEngine::category(const QString &categoryId)
//      const
extern "C" Q_DECL_EXPORT
QPlaceCategory *ritual_own_ZNK19QPlaceManagerEngine8categoryERK7QString(
    const QPlaceManagerEngine *self,
    const QString *categoryId) {
  return new QPlaceCategory(
      self->QPlaceManagerEngine::category(
          *categoryId));
}

//  QUrl QPlaceManagerEngine::constructIconUrl(const QPlaceIcon &icon, const
//      QSize &size) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_own_ZNK19QPlaceManagerEngine16constructIconUrlERK10QPlaceIconRK5QSize(
    const QPlaceManagerEngine *self,
    const QPlaceIcon *icon,
    const QSize *size) {
  return new QUrl(self->QPlaceManagerEngine::constructIconUrl(*icon, *size));
}

//  QPlace QPlaceManagerEngine::compatiblePlace(const QPlace &original) const
extern "C" Q_DECL_EXPORT
QPlace *ritual_own_ZNK19QPlaceManagerEngine15compatiblePlaceERK6QPlace(
    const QPlaceManagerEngine *self,
    const QPlace *original) {
  return new QPlace(self->QPlaceManagerEngine::compatiblePlace(*original));
}

//  QPlaceMatchReply *QPlaceManagerEngine::matchingPlaces(const
//      QPlaceMatchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceMatchReply *ritual_own_ZN19QPlaceManagerEngine14matchingPlacesERK18QPlaceMatchRequest(
    QPlaceManagerEngine *self,
    const QPlaceMatchRequest *request) {
  return self->QPlaceManagerEngine::matchingPlaces(*request);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPlaceManagerEnginePrivate *
//      QPlaceManagerEngine::d_ptr
extern "C" Q_DECL_EXPORT
QPlaceManagerEnginePrivate *ritual_get_19QPlaceManagerEngine5d_ptr(
    QPlaceManagerEngine *self) {
  return self->d_ptr;
}

//  writes the data member QPlaceManagerEnginePrivate *
//      QPlaceManagerEngine::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_19QPlaceManagerEngine5d_ptr(
    QPlaceManagerEngine *self,
    QPlaceManagerEnginePrivate *value) {
  self->d_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QStringList QPlaceManagerEngine::childCategoryIds(const QString
//      &categoryId) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK19QPlaceManagerEngine16childCategoryIdsERK7QString(
    const QPlaceManagerEngine *self,
    const QString *categoryId) {
  return new QList<QString>(
      self->QPlaceManagerEngine::childCategoryIds(
          *categoryId));
}

//  QList<QPlaceCategory> QPlaceManagerEngine::childCategories(const QString
//      &parentId) const
extern "C" Q_DECL_EXPORT
QList<QPlaceCategory> *ritual_own_ZNK19QPlaceManagerEngine15childCategoriesERK7QString(
    const QPlaceManagerEngine *self,
    const QString *parentId) {
  return new QList<QPlaceCategory>(
      self->QPlaceManagerEngine::childCategories(
          *parentId));
}

//  QList<QLocale> QPlaceManagerEngine::locales() const
extern "C" Q_DECL_EXPORT
QList<QLocale> *ritual_own_ZNK19QPlaceManagerEngine7localesEv(
    const QPlaceManagerEngine *self) {
  return new QList<QLocale>(self->QPlaceManagerEngine::locales());
}

//  void QPlaceManagerEngine::setLocales(const QList<QLocale> &locales)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QPlaceManagerEngine10setLocalesERK5QListI7QLocaleE(
    QPlaceManagerEngine *self,
    const QList<QLocale> *locales) {
  self->QPlaceManagerEngine::setLocales(*locales);
}
