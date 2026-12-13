//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qwindowsmimeconverter.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: Qt's 'qt_windows.h' is pulled in, as Qt's
//  qwindowsmimeconverter.cpp does, for the COM structs FORMATETC and
//  STGMEDIUM, which Qt's header only names and the rituals that give a
//  QList<FORMATETC> need whole. Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-12: CuteQWindowsMimeConverter hands Python
//  each FORMATETC with its size, as bytes to read, and takes Python's
//  'formatsForMime' too (taken[5]), so that it fills in every function
//  Qt's class leaves open; ritual_ZN21QWindowsMimeConverterC1Ev,
//  ritual_cute_windows_mime_formatetc_size,
//  ritual_cute_windows_mime_formats_make and
//  ritual_cute_windows_mime_formats_add written by hand that day and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#if defined(Q_OS_WIN)
#include <QtGui/QtGui>
#include <QtGui/qwindowsmimeconverter.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qt_windows.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#include <cstring>
#include <utility>
#include <QtCore/QList>
#include <QtCore/QString>

//  A QWindowsMimeConverter that Python can take functions over in. Every QWindowsMimeConverter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
//  Written by hand on 2026-12-12: each FORMATETC is handed with its size
//  after it, which Python reads it by, as bytes; see the class file.
typedef bool (*CuteQWindowsMimeConverterCall0)(const void *, const FORMATETC *, long long, const QMimeData *, int *);
typedef bool (*CuteQWindowsMimeConverterCall1)(const void *, const FORMATETC *, long long, const QMimeData *, STGMEDIUM *, int *);
typedef bool (*CuteQWindowsMimeConverterCall2)(const void *, const QString *, IDataObject *, int *);
typedef const QVariant * (*CuteQWindowsMimeConverterCall3)(const void *, const QString *, IDataObject *, const QMetaType *, int *);
typedef QString * (*CuteQWindowsMimeConverterCall4)(const void *, const FORMATETC *, long long, int *);
typedef void * (*CuteQWindowsMimeConverterCall5)(const void *, const QString *, const QMimeData *, int *);
class CuteQWindowsMimeConverter : public QWindowsMimeConverter {
public:
  using QWindowsMimeConverter::QWindowsMimeConverter;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK21QWindowsMimeConverter18canConvertFromMimeERK12tagFORMATETCPK9QMimeData")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QWindowsMimeConverter15convertFromMimeERK12tagFORMATETCPK9QMimeDataP12tagSTGMEDIUM")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QWindowsMimeConverter16canConvertToMimeERK7QStringP11IDataObject")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QWindowsMimeConverter13convertToMimeERK7QStringP11IDataObject9QMetaType")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QWindowsMimeConverter13mimeForFormatERK12tagFORMATETC")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QWindowsMimeConverter14formatsForMimeERK7QStringPK9QMimeData")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  bool QWindowsMimeConverter::canConvertFromMime(const FORMATETC
  //      &formatetc, const QMimeData *mimeData) const
  bool canConvertFromMime(
      const FORMATETC &formatetc,
      const QMimeData *mimeData) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQWindowsMimeConverterCall0 call = reinterpret_cast<CuteQWindowsMimeConverterCall0>(taken[0]);
      bool given = call(this, &formatetc, static_cast<long long>(sizeof(FORMATETC)), mimeData, &handled);
      if (handled) return given;
    }
    return bool();
  }

  //  bool QWindowsMimeConverter::convertFromMime(const FORMATETC
  //      &formatetc, const QMimeData *mimeData, STGMEDIUM *pmedium) const
  bool convertFromMime(
      const FORMATETC &formatetc,
      const QMimeData *mimeData,
      STGMEDIUM *pmedium) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQWindowsMimeConverterCall1 call = reinterpret_cast<CuteQWindowsMimeConverterCall1>(taken[1]);
      bool given = call(this, &formatetc, static_cast<long long>(sizeof(FORMATETC)), mimeData, pmedium, &handled);
      if (handled) return given;
    }
    return bool();
  }

  //  bool QWindowsMimeConverter::canConvertToMime(const QString &mimeType,
  //      IDataObject *pDataObj) const
  bool canConvertToMime(
      const QString &mimeType,
      IDataObject *pDataObj) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQWindowsMimeConverterCall2 call = reinterpret_cast<CuteQWindowsMimeConverterCall2>(taken[2]);
      bool given = call(this, &mimeType, pDataObj, &handled);
      if (handled) return given;
    }
    return bool();
  }

  //  QVariant QWindowsMimeConverter::convertToMime(const QString
  //      &mimeType, IDataObject *pDataObj, QMetaType preferredType) const
  QVariant convertToMime(
      const QString &mimeType,
      IDataObject *pDataObj,
      QMetaType preferredType) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQWindowsMimeConverterCall3 call = reinterpret_cast<CuteQWindowsMimeConverterCall3>(taken[3]);
      const QVariant * given = call(this, &mimeType, pDataObj, &preferredType, &handled);
      if (handled && given) return *given;
    }
    return QVariant();
  }

  //  QString QWindowsMimeConverter::mimeForFormat(const FORMATETC
  //      &formatetc) const
  QString mimeForFormat(const FORMATETC &formatetc) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQWindowsMimeConverterCall4 call = reinterpret_cast<CuteQWindowsMimeConverterCall4>(taken[4]);
      QString * given = call(this, &formatetc, static_cast<long long>(sizeof(FORMATETC)), &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QString();
  }

  //  QList<FORMATETC> QWindowsMimeConverter::formatsForMime(const QString
  //      &mimeType, const QMimeData *mimeData) const
  //  Written by hand on 2026-12-12: Python hands back the address of a new
  //  list it made by ritual_cute_windows_mime_formats_make and filled by
  //  ritual_cute_windows_mime_formats_add, which this takes over and
  //  removes; see QWindowsMimeConverter._createTakenCall.
  QList<FORMATETC> formatsForMime(
      const QString &mimeType,
      const QMimeData *mimeData) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQWindowsMimeConverterCall5 call = reinterpret_cast<CuteQWindowsMimeConverterCall5>(taken[5]);
      void * given = call(this, &mimeType, mimeData, &handled);
      if (handled && given) {
        QList<FORMATETC> *made = static_cast<QList<FORMATETC> *>(given);
        QList<FORMATETC> back(std::move(*made));
        delete made;
        return back;
      }
    }
    return QList<FORMATETC>();
  }
};

//  QWindowsMimeConverter::QWindowsMimeConverter()
//  Written by hand on 2026-12-12: the Cute++ class fills in every function
//  Qt's class leaves open since that day. Qt's constructor registers the
//  converter with Qt's platform plugin for Windows; Python checks first
//  that there is one, as Qt's own code asserts.
extern "C" Q_DECL_EXPORT
QWindowsMimeConverter *ritual_ZN21QWindowsMimeConverterC1Ev() {
  return new CuteQWindowsMimeConverter();
}

//  QWindowsMimeConverter::~QWindowsMimeConverter()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWindowsMimeConverterD1Ev(QWindowsMimeConverter *self) {
  delete self;
}

//  int QWindowsMimeConverter::registerMimeType(const QString &mimeType)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QWindowsMimeConverter16registerMimeTypeERK7QString(
    const QString *mimeType) {
  return QWindowsMimeConverter::registerMimeType(*mimeType);
}

//  bool QWindowsMimeConverter::canConvertFromMime(const FORMATETC
//      &formatetc, const QMimeData *mimeData) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QWindowsMimeConverter18canConvertFromMimeERK12tagFORMATETCPK9QMimeData(
    const QWindowsMimeConverter *self,
    const FORMATETC *formatetc,
    const QMimeData *mimeData) {
  return self->canConvertFromMime(*formatetc, mimeData);
}

//  bool QWindowsMimeConverter::convertFromMime(const FORMATETC &formatetc,
//      const QMimeData *mimeData, STGMEDIUM *pmedium) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QWindowsMimeConverter15convertFromMimeERK12tagFORMATETCPK9QMimeDataP12tagSTGMEDIUM(
    const QWindowsMimeConverter *self,
    const FORMATETC *formatetc,
    const QMimeData *mimeData,
    STGMEDIUM *pmedium) {
  return self->convertFromMime(*formatetc, mimeData, pmedium);
}

//  QList<FORMATETC> QWindowsMimeConverter::formatsForMime(const QString
//      &mimeType, const QMimeData *mimeData) const
extern "C" Q_DECL_EXPORT
QList<FORMATETC> *ritual_ZNK21QWindowsMimeConverter14formatsForMimeERK7QStringPK9QMimeData(
    const QWindowsMimeConverter *self,
    const QString *mimeType,
    const QMimeData *mimeData) {
  return new QList<FORMATETC>(self->formatsForMime(*mimeType, mimeData));
}

//  bool QWindowsMimeConverter::canConvertToMime(const QString &mimeType,
//      IDataObject *pDataObj) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QWindowsMimeConverter16canConvertToMimeERK7QStringP11IDataObject(
    const QWindowsMimeConverter *self,
    const QString *mimeType,
    IDataObject *pDataObj) {
  return self->canConvertToMime(*mimeType, pDataObj);
}

//  QVariant QWindowsMimeConverter::convertToMime(const QString &mimeType,
//      IDataObject *pDataObj, QMetaType preferredType) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK21QWindowsMimeConverter13convertToMimeERK7QStringP11IDataObject9QMetaType(
    const QWindowsMimeConverter *self,
    const QString *mimeType,
    IDataObject *pDataObj,
    const QMetaType *preferredType) {
  return new QVariant(
      self->convertToMime(
          *mimeType,
          pDataObj,
          *preferredType));
}

//  QString QWindowsMimeConverter::mimeForFormat(const FORMATETC &formatetc)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QWindowsMimeConverter13mimeForFormatERK12tagFORMATETC(
    const QWindowsMimeConverter *self,
    const FORMATETC *formatetc) {
  return new QString(self->mimeForFormat(*formatetc));
}

//  a Python function taken by a CuteQWindowsMimeConverter, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowsMimeConverter(
    QWindowsMimeConverter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowsMimeConverter *>(self)->take(key, call);
}

//  a QList<FORMATETC> a ritual of QWindowsMimeConverter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWindowsMimeConverter__QList_FORMATETC(
    QList<FORMATETC> *self) {
  delete self;
}

//  Written by hand on 2026-12-12: the size of Windows' FORMATETC, which
//  Python hands over and reads as bytes of that many.
extern "C" Q_DECL_EXPORT
long long ritual_cute_windows_mime_formatetc_size() {
  return static_cast<long long>(sizeof(FORMATETC));
}

//  Written by hand on 2026-12-12: a new empty QList<FORMATETC>, which
//  Python fills by ritual_cute_windows_mime_formats_add and hands back to
//  the Cute++ class, which takes it over and removes it.
extern "C" Q_DECL_EXPORT
QList<FORMATETC> *ritual_cute_windows_mime_formats_make() {
  return new QList<FORMATETC>();
}

//  Written by hand on 2026-12-12: one FORMATETC put at the end of the
//  list, copied from the 'sizeof(FORMATETC)' bytes at 'formatetc', which
//  Python checked the length of.
extern "C" Q_DECL_EXPORT
void ritual_cute_windows_mime_formats_add(
    QList<FORMATETC> *list,
    const void *formatetc) {
  FORMATETC format;
  std::memcpy(&format, formatetc, sizeof(FORMATETC));
  list->append(format);
}

#endif  // defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(Q_OS_WIN)

//  the QMetaType of QWindowsMimeConverter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowsMimeConverter() {
  return new QMetaType(QMetaType::fromType<QWindowsMimeConverter>());
}

#endif  // defined(Q_OS_WIN)
