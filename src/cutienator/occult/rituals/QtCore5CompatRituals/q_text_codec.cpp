//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/qtextcodec.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore5Compat/qcore5global.h>
#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
#include <QtCore5Compat/qtextcodec.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qchar.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>

//  A QTextCodec that Python can take functions over in. Every QTextCodec
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQTextCodecCall0)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QList<QByteArray> * (*CuteQTextCodecCall1)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef int (*CuteQTextCodecCall2)(const void *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef QString * (*CuteQTextCodecCall3)(const void *, const char *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
typedef const QByteArray * (*CuteQTextCodecCall4)(const void *, const QChar *, int, QTextCodec::ConverterState *, int *);
#endif  // QT_CONFIG(textcodec)
class CuteQTextCodec : public QTextCodec {
public:
  using QTextCodec::QTextCodec;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec4nameEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec7aliasesEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec7mibEnumEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec16convertToUnicodeEPKciPN20QStringConverterBase5StateE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)
    if (!std::strcmp(key, "_ZNK10QTextCodec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(textcodec)
    return false;
  }

#if QT_CONFIG(textcodec)
  //  QByteArray QTextCodec::name() const
  QByteArray name() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTextCodecCall0 cuteCall = reinterpret_cast<CuteQTextCodecCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QByteArray();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QList<QByteArray> QTextCodec::aliases() const
  QList<QByteArray> aliases() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTextCodecCall1 cuteCall = reinterpret_cast<CuteQTextCodecCall1>(taken[1]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTextCodec::aliases();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  int QTextCodec::mibEnum() const
  int mibEnum() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTextCodecCall2 cuteCall = reinterpret_cast<CuteQTextCodecCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QString QTextCodec::convertToUnicode(const char *in, int length,
  //      ConverterState *state) const
  QString convertToUnicode(
      const char *in,
      int length,
      QTextCodec::ConverterState *state) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTextCodecCall3 cuteCall = reinterpret_cast<CuteQTextCodecCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, in, length, state, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // QT_CONFIG(textcodec)

#if QT_CONFIG(textcodec)
  //  QByteArray QTextCodec::convertFromUnicode(const QChar *in, int
  //      length, ConverterState *state) const
  QByteArray convertFromUnicode(
      const QChar *in,
      int length,
      QTextCodec::ConverterState *state) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTextCodecCall4 cuteCall = reinterpret_cast<CuteQTextCodecCall4>(taken[4]);
      const QByteArray * cuteGiven = cuteCall(this, in, length, state, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QByteArray();
  }
#endif  // QT_CONFIG(textcodec)
};

//  QTextCodec *QTextCodec::codecForName(const QByteArray &name)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec12codecForNameERK10QByteArray(
    const QByteArray *name) {
  return QTextCodec::codecForName(*name);
}

//  QTextCodec *QTextCodec::codecForName(const char *name)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec12codecForNameEPKc(const char *name) {
  return QTextCodec::codecForName(name);
}

//  QTextCodec *QTextCodec::codecForMib(int mib)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec11codecForMibEi(int mib) {
  return QTextCodec::codecForMib(mib);
}

//  QList<QByteArray> QTextCodec::availableCodecs()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN10QTextCodec15availableCodecsEv() {
  return new QList<QByteArray>(QTextCodec::availableCodecs());
}

//  QList<int> QTextCodec::availableMibs()
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZN10QTextCodec13availableMibsEv() {
  return new QList<int>(QTextCodec::availableMibs());
}

//  QTextCodec *QTextCodec::codecForLocale()
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec14codecForLocaleEv() {
  return QTextCodec::codecForLocale();
}

//  void QTextCodec::setCodecForLocale(QTextCodec *c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextCodec17setCodecForLocaleEPS_(QTextCodec *c) {
  QTextCodec::setCodecForLocale(c);
}

//  QTextCodec *QTextCodec::codecForTr()
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec10codecForTrEv() {
  return QTextCodec::codecForTr();
}

//  QTextCodec *QTextCodec::codecForHtml(const QByteArray &ba)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec12codecForHtmlERK10QByteArray(
    const QByteArray *ba) {
  return QTextCodec::codecForHtml(*ba);
}

//  QTextCodec *QTextCodec::codecForHtml(const QByteArray &ba, QTextCodec
//      *defaultCodec)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec12codecForHtmlERK10QByteArrayPS_(
    const QByteArray *ba,
    QTextCodec *defaultCodec) {
  return QTextCodec::codecForHtml(*ba, defaultCodec);
}

//  QTextCodec *QTextCodec::codecForUtfText(const QByteArray &ba)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec15codecForUtfTextERK10QByteArray(
    const QByteArray *ba) {
  return QTextCodec::codecForUtfText(*ba);
}

//  QTextCodec *QTextCodec::codecForUtfText(const QByteArray &ba, QTextCodec
//      *defaultCodec)
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodec15codecForUtfTextERK10QByteArrayPS_(
    const QByteArray *ba,
    QTextCodec *defaultCodec) {
  return QTextCodec::codecForUtfText(*ba, defaultCodec);
}

//  bool QTextCodec::canEncode(QChar a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextCodec9canEncodeE5QChar(
    const QTextCodec *self,
    const QChar *a0) {
  return self->canEncode(*a0);
}

//  bool QTextCodec::canEncode(const QString &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextCodec9canEncodeERK7QString(
    const QTextCodec *self,
    const QString *a0) {
  return self->canEncode(*a0);
}

//  bool QTextCodec::canEncode(QStringView a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTextCodec9canEncodeE11QStringView(
    const QTextCodec *self,
    const QString *a0) {
  return self->canEncode(QStringView(*a0));
}

//  QString QTextCodec::toUnicode(const QByteArray &a0) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QTextCodec9toUnicodeERK10QByteArray(
    const QTextCodec *self,
    const QByteArray *a0) {
  return new QString(self->toUnicode(*a0));
}

//  QString QTextCodec::toUnicode(const char *chars) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QTextCodec9toUnicodeEPKc(
    const QTextCodec *self,
    const char *chars) {
  return new QString(self->toUnicode(chars));
}

//  QByteArray QTextCodec::fromUnicode(const QString &uc) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QTextCodec11fromUnicodeERK7QString(
    const QTextCodec *self,
    const QString *uc) {
  return new QByteArray(self->fromUnicode(*uc));
}

//  QByteArray QTextCodec::fromUnicode(QStringView uc) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QTextCodec11fromUnicodeE11QStringView(
    const QTextCodec *self,
    const QString *uc) {
  return new QByteArray(self->fromUnicode(QStringView(*uc)));
}

//  QString QTextCodec::toUnicode(const char *in, int length, ConverterState
//      *state) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QTextCodec9toUnicodeEPKciPN20QStringConverterBase5StateE(
    const QTextCodec *self,
    const char *in,
    int length,
    QTextCodec::ConverterState *state) {
  return new QString(self->toUnicode(in, length, state));
}

//  QByteArray QTextCodec::fromUnicode(const QChar *in, int length,
//      ConverterState *state) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QTextCodec11fromUnicodeEPK5QChariPN20QStringConverterBase5StateE(
    const QTextCodec *self,
    const QChar *in,
    int length,
    QTextCodec::ConverterState *state) {
  return new QByteArray(self->fromUnicode(in, length, state));
}

//  QTextDecoder *QTextCodec::makeDecoder(ConversionFlags flags) const
extern "C" Q_DECL_EXPORT
QTextDecoder *ritual_ZNK10QTextCodec11makeDecoderE6QFlagsIN20QStringConverterBase4FlagEE(
    const QTextCodec *self,
    int flags) {
  return self->makeDecoder(
      QFlags<QStringConverterBase::Flag>::fromInt(flags));
}

//  QTextEncoder *QTextCodec::makeEncoder(ConversionFlags flags) const
extern "C" Q_DECL_EXPORT
QTextEncoder *ritual_ZNK10QTextCodec11makeEncoderE6QFlagsIN20QStringConverterBase4FlagEE(
    const QTextCodec *self,
    int flags) {
  return self->makeEncoder(
      QFlags<QStringConverterBase::Flag>::fromInt(flags));
}

//  QByteArray QTextCodec::name() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QTextCodec4nameEv(const QTextCodec *self) {
  return new QByteArray(self->name());
}

//  QList<QByteArray> QTextCodec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK10QTextCodec7aliasesEv(const QTextCodec *self) {
  return new QList<QByteArray>(self->aliases());
}

//  int QTextCodec::mibEnum() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTextCodec7mibEnumEv(const QTextCodec *self) {
  return self->mibEnum();
}

//  QString QTextCodec::convertToUnicode(const char *in, int length,
//      ConverterState *state) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QTextCodec16convertToUnicodeEPKciPN20QStringConverterBase5StateE(
    const QTextCodec *self,
    const char *in,
    int length,
    QTextCodec::ConverterState *state) {
  return new QString(self->convertToUnicode(in, length, state));
}

//  QByteArray QTextCodec::convertFromUnicode(const QChar *in, int length,
//      ConverterState *state) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QTextCodec18convertFromUnicodeEPK5QChariPN20QStringConverterBase5StateE(
    const QTextCodec *self,
    const QChar *in,
    int length,
    QTextCodec::ConverterState *state) {
  return new QByteArray(self->convertFromUnicode(in, length, state));
}

//  QTextCodec::~QTextCodec()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTextCodecD1Ev(QTextCodec *self) {
  delete self;
}

//  a Python function taken by a CuteQTextCodec, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextCodec(QTextCodec *self, const char *key, void *call) {
  return static_cast<CuteQTextCodec *>(self)->take(key, call);
}

//  a QList<int> a ritual of QTextCodec gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextCodec__QList_int(QList<int> *self) {
  delete self;
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)

//  QList<QTextCodec *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextCodec *> *ritual_list_make_QTextCodec_ptr() {
  return new QList<QTextCodec *>();
}

//  void QList<QTextCodec *>::append(const QTextCodec * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextCodec_ptr(
    QList<QTextCodec *> *self,
    QTextCodec *element) {
  self->append(element);
}

//  qsizetype QList<QTextCodec *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextCodec_ptr(const QList<QTextCodec *> *self) {
  return self->size();
}

//  const QTextCodec * &QList<QTextCodec *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_list_at_QTextCodec_ptr(
    const QList<QTextCodec *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTextCodec *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextCodec_ptr(QList<QTextCodec *> *self) {
  delete self;
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)

//  QList<QByteArray> QTextCodec::aliases() const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_own_ZNK10QTextCodec7aliasesEv(
    const QTextCodec *self) {
  return new QList<QByteArray>(self->QTextCodec::aliases());
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)

//  QHash<QByteArray, QTextCodec *>: QHash<QByteArray, QTextCodec *>()
extern "C" Q_DECL_EXPORT
QHash<QByteArray, QTextCodec *> *ritual_map_make_QHash_QByteArray_QTextCodec_ptr() {
  return new QHash<QByteArray, QTextCodec *>();
}

//  QHash<QByteArray, QTextCodec *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QByteArray_QTextCodec_ptr(
    QHash<QByteArray, QTextCodec *> *self,
    const QByteArray *key,
    QTextCodec *value) {
  self->insert(*key, value);
}

//  QHash<QByteArray, QTextCodec *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QByteArray_QTextCodec_ptr(
    const QHash<QByteArray, QTextCodec *> *self) {
  return self->size();
}

//  QHash<QByteArray, QTextCodec *>: the key at a place
extern "C" Q_DECL_EXPORT
QByteArray *ritual_map_key_QHash_QByteArray_QTextCodec_ptr(
    const QHash<QByteArray, QTextCodec *> *self,
    long long index) {
  return new QByteArray(*std::next(self->keyBegin(), index));
}

//  QHash<QByteArray, QTextCodec *>: the value at a place
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_map_value_QHash_QByteArray_QTextCodec_ptr(
    const QHash<QByteArray, QTextCodec *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QByteArray, QTextCodec *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QByteArray_QTextCodec_ptr(
    const QHash<QByteArray, QTextCodec *> *self,
    const QByteArray *key) {
  return self->contains(*key);
}

//  QHash<QByteArray, QTextCodec *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_map_get_QHash_QByteArray_QTextCodec_ptr(
    const QHash<QByteArray, QTextCodec *> *self,
    const QByteArray *key) {
  return self->value(*key);
}

//  QHash<QByteArray, QTextCodec *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QByteArray_QTextCodec_ptr(
    QHash<QByteArray, QTextCodec *> *self) {
  delete self;
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textcodec)
#if QT_CONFIG(textcodec)

//  QTextCodec::QTextCodec()
extern "C" Q_DECL_EXPORT
QTextCodec *ritual_ZN10QTextCodecC1Ev() {
  return new CuteQTextCodec();
}

//  the QMetaType of QTextCodec, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextCodec() {
  return new QMetaType(QMetaType::fromType<QTextCodec>());
}

//  the QMetaType of QList<QTextCodec *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextCodec_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTextCodec *>>());
}

//  the QMetaSequence of QList<QTextCodec *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextCodec_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextCodec *>>());
}

//  the QMetaType of QHash<QByteArray, QTextCodec *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QByteArray_QTextCodec_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QByteArray, QTextCodec *>>());
}

//  the QMetaAssociation of QHash<QByteArray, QTextCodec *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QByteArray_QTextCodec_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QByteArray, QTextCodec *>>());
}

#endif  // QT_CONFIG(textcodec)
#endif  // QT_CONFIG(textcodec)
