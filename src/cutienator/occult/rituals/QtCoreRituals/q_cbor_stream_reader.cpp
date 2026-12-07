//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcborstreamreader.h, Qt 6.12.0. Changes made here are lost, save
//  ritual_cute_cbor_read_string, ritual_cute_cbor_read_utf8_string,
//  ritual_cute_cbor_read_byte_array, ritual_cute_cbor_read_string_helper,
//  ritual_cute_cbor_read_utf8_string_helper,
//  ritual_cute_cbor_read_byte_array_helper,
//  ritual_cute_cbor_read_string_chunk and ritual_cute_cbor_preparse (with
//  CuteCborParser, CuteCborValue, CuteCborStreamReaderPrivate and
//  cuteCborPreparse), written by hand on 2026-12-06 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtCore/qglobal.h>
#if QT_CONFIG(cborstreamreader)
#if QT_CONFIG(cborstreamreader)
#include <QtCore/qcborstreamreader.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qcborcommon.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtCore/qendian.h>
#include <QtCore/qiodevice.h>
#include <QtCore/qstack.h>

//  QCborStreamReader::QCborStreamReader()
extern "C" Q_DECL_EXPORT
QCborStreamReader *ritual_ZN17QCborStreamReaderC1Ev() {
  return new QCborStreamReader();
}

//  QCborStreamReader::QCborStreamReader(const char *data, qsizetype len)
extern "C" Q_DECL_EXPORT
QCborStreamReader *ritual_ZN17QCborStreamReaderC1EPKcx(
    const char *data,
    qsizetype len) {
  return new QCborStreamReader(data, len);
}

//  QCborStreamReader::QCborStreamReader(const quint8 *data, qsizetype len)
extern "C" Q_DECL_EXPORT
QCborStreamReader *ritual_ZN17QCborStreamReaderC1EPKhx(
    const quint8 *data,
    qsizetype len) {
  return new QCborStreamReader(data, len);
}

//  QCborStreamReader::QCborStreamReader(const QByteArray &data)
extern "C" Q_DECL_EXPORT
QCborStreamReader *ritual_ZN17QCborStreamReaderC1ERK10QByteArray(
    const QByteArray *data) {
  return new QCborStreamReader(*data);
}

//  QCborStreamReader::QCborStreamReader(QIODevice *device)
extern "C" Q_DECL_EXPORT
QCborStreamReader *ritual_ZN17QCborStreamReaderC1EP9QIODevice(
    QIODevice *device) {
  return new QCborStreamReader(device);
}

//  QCborStreamReader::~QCborStreamReader()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReaderD1Ev(QCborStreamReader *self) {
  delete self;
}

//  void QCborStreamReader::setDevice(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReader9setDeviceEP9QIODevice(
    QCborStreamReader *self,
    QIODevice *device) {
  self->setDevice(device);
}

//  QIODevice *QCborStreamReader::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK17QCborStreamReader6deviceEv(
    const QCborStreamReader *self) {
  return self->device();
}

//  void QCborStreamReader::addData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReader7addDataERK10QByteArray(
    QCborStreamReader *self,
    const QByteArray *data) {
  self->addData(*data);
}

//  void QCborStreamReader::addData(const char *data, qsizetype len)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReader7addDataEPKcx(
    QCborStreamReader *self,
    const char *data,
    qsizetype len) {
  self->addData(data, len);
}

//  void QCborStreamReader::addData(const quint8 *data, qsizetype len)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReader7addDataEPKhx(
    QCborStreamReader *self,
    const quint8 *data,
    qsizetype len) {
  self->addData(data, len);
}

//  void QCborStreamReader::reparse()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReader7reparseEv(QCborStreamReader *self) {
  self->reparse();
}

//  void QCborStreamReader::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReader5clearEv(QCborStreamReader *self) {
  self->clear();
}

//  void QCborStreamReader::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QCborStreamReader5resetEv(QCborStreamReader *self) {
  self->reset();
}

//  QCborError QCborStreamReader::lastError() const
extern "C" Q_DECL_EXPORT
QCborError *ritual_ZNK17QCborStreamReader9lastErrorEv(
    const QCborStreamReader *self) {
  return new QCborError(self->lastError());
}

//  qint64 QCborStreamReader::currentOffset() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QCborStreamReader13currentOffsetEv(
    const QCborStreamReader *self) {
  return self->currentOffset();
}

//  bool QCborStreamReader::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader7isValidEv(const QCborStreamReader *self) {
  return self->isValid();
}

//  int QCborStreamReader::containerDepth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QCborStreamReader14containerDepthEv(
    const QCborStreamReader *self) {
  return self->containerDepth();
}

//  QCborStreamReader::Type QCborStreamReader::parentContainerType() const
extern "C" Q_DECL_EXPORT
QCborStreamReader::Type ritual_ZNK17QCborStreamReader19parentContainerTypeEv(
    const QCborStreamReader *self) {
  return self->parentContainerType();
}

//  bool QCborStreamReader::hasNext() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader7hasNextEv(const QCborStreamReader *self) {
  return self->hasNext();
}

//  bool QCborStreamReader::next(int maxRecursion)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader4nextEi(
    QCborStreamReader *self,
    int maxRecursion) {
  return self->next(maxRecursion);
}

//  Type QCborStreamReader::type() const
extern "C" Q_DECL_EXPORT
QCborStreamReader::Type ritual_ZNK17QCborStreamReader4typeEv(
    const QCborStreamReader *self) {
  return self->type();
}

//  bool QCborStreamReader::isUnsignedInteger() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader17isUnsignedIntegerEv(
    const QCborStreamReader *self) {
  return self->isUnsignedInteger();
}

//  bool QCborStreamReader::isNegativeInteger() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader17isNegativeIntegerEv(
    const QCborStreamReader *self) {
  return self->isNegativeInteger();
}

//  bool QCborStreamReader::isInteger() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader9isIntegerEv(
    const QCborStreamReader *self) {
  return self->isInteger();
}

//  bool QCborStreamReader::isByteArray() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader11isByteArrayEv(
    const QCborStreamReader *self) {
  return self->isByteArray();
}

//  bool QCborStreamReader::isString() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader8isStringEv(
    const QCborStreamReader *self) {
  return self->isString();
}

//  bool QCborStreamReader::isArray() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader7isArrayEv(const QCborStreamReader *self) {
  return self->isArray();
}

//  bool QCborStreamReader::isMap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader5isMapEv(const QCborStreamReader *self) {
  return self->isMap();
}

//  bool QCborStreamReader::isTag() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader5isTagEv(const QCborStreamReader *self) {
  return self->isTag();
}

//  bool QCborStreamReader::isSimpleType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader12isSimpleTypeEv(
    const QCborStreamReader *self) {
  return self->isSimpleType();
}

//  bool QCborStreamReader::isFloat16() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader9isFloat16Ev(
    const QCborStreamReader *self) {
  return self->isFloat16();
}

//  bool QCborStreamReader::isFloat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader7isFloatEv(const QCborStreamReader *self) {
  return self->isFloat();
}

//  bool QCborStreamReader::isDouble() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader8isDoubleEv(
    const QCborStreamReader *self) {
  return self->isDouble();
}

//  bool QCborStreamReader::isInvalid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader9isInvalidEv(
    const QCborStreamReader *self) {
  return self->isInvalid();
}

//  bool QCborStreamReader::isSimpleType(QCborSimpleType st) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader12isSimpleTypeE15QCborSimpleType(
    const QCborStreamReader *self,
    QCborSimpleType st) {
  return self->isSimpleType(st);
}

//  bool QCborStreamReader::isFalse() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader7isFalseEv(const QCborStreamReader *self) {
  return self->isFalse();
}

//  bool QCborStreamReader::isTrue() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader6isTrueEv(const QCborStreamReader *self) {
  return self->isTrue();
}

//  bool QCborStreamReader::isBool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader6isBoolEv(const QCborStreamReader *self) {
  return self->isBool();
}

//  bool QCborStreamReader::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader6isNullEv(const QCborStreamReader *self) {
  return self->isNull();
}

//  bool QCborStreamReader::isUndefined() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader11isUndefinedEv(
    const QCborStreamReader *self) {
  return self->isUndefined();
}

//  bool QCborStreamReader::isLengthKnown() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader13isLengthKnownEv(
    const QCborStreamReader *self) {
  return self->isLengthKnown();
}

//  quint64 QCborStreamReader::length() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK17QCborStreamReader6lengthEv(
    const QCborStreamReader *self) {
  return self->length();
}

//  bool QCborStreamReader::isContainer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader11isContainerEv(
    const QCborStreamReader *self) {
  return self->isContainer();
}

//  bool QCborStreamReader::enterContainer()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader14enterContainerEv(
    QCborStreamReader *self) {
  return self->enterContainer();
}

//  bool QCborStreamReader::leaveContainer()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader14leaveContainerEv(
    QCborStreamReader *self) {
  return self->leaveContainer();
}

//  bool QCborStreamReader::readAndAppendToString(QString &dst)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader21readAndAppendToStringER7QString(
    QCborStreamReader *self,
    QString *dst) {
  return self->readAndAppendToString(*dst);
}

//  bool QCborStreamReader::readAndAppendToUtf8String(QByteArray &dst)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader25readAndAppendToUtf8StringER10QByteArray(
    QCborStreamReader *self,
    QByteArray *dst) {
  return self->readAndAppendToUtf8String(*dst);
}

//  bool QCborStreamReader::readAndAppendToByteArray(QByteArray &dst)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader24readAndAppendToByteArrayER10QByteArray(
    QCborStreamReader *self,
    QByteArray *dst) {
  return self->readAndAppendToByteArray(*dst);
}

//  qsizetype QCborStreamReader::currentStringChunkSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QCborStreamReader22currentStringChunkSizeEv(
    const QCborStreamReader *self) {
  return self->currentStringChunkSize();
}

//  bool QCborStreamReader::toBool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QCborStreamReader6toBoolEv(const QCborStreamReader *self) {
  return self->toBool();
}

//  QCborTag QCborStreamReader::toTag() const
extern "C" Q_DECL_EXPORT
QCborTag ritual_ZNK17QCborStreamReader5toTagEv(
    const QCborStreamReader *self) {
  return self->toTag();
}

//  quint64 QCborStreamReader::toUnsignedInteger() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK17QCborStreamReader17toUnsignedIntegerEv(
    const QCborStreamReader *self) {
  return self->toUnsignedInteger();
}

//  QCborNegativeInteger QCborStreamReader::toNegativeInteger() const
extern "C" Q_DECL_EXPORT
QCborNegativeInteger ritual_ZNK17QCborStreamReader17toNegativeIntegerEv(
    const QCborStreamReader *self) {
  return self->toNegativeInteger();
}

//  QCborSimpleType QCborStreamReader::toSimpleType() const
extern "C" Q_DECL_EXPORT
QCborSimpleType ritual_ZNK17QCborStreamReader12toSimpleTypeEv(
    const QCborStreamReader *self) {
  return self->toSimpleType();
}

//  qfloat16 QCborStreamReader::toFloat16() const
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZNK17QCborStreamReader9toFloat16Ev(
    const QCborStreamReader *self) {
  return new qfloat16(self->toFloat16());
}

//  float QCborStreamReader::toFloat() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK17QCborStreamReader7toFloatEv(
    const QCborStreamReader *self) {
  return self->toFloat();
}

//  double QCborStreamReader::toDouble() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK17QCborStreamReader8toDoubleEv(
    const QCborStreamReader *self) {
  return self->toDouble();
}

//  qint64 QCborStreamReader::toInteger() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK17QCborStreamReader9toIntegerEv(
    const QCborStreamReader *self) {
  return self->toInteger();
}

//  QString QCborStreamReader::readAllString()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QCborStreamReader13readAllStringEv(
    QCborStreamReader *self) {
  return new QString(self->readAllString());
}

//  QByteArray QCborStreamReader::readAllUtf8String()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN17QCborStreamReader17readAllUtf8StringEv(
    QCborStreamReader *self) {
  return new QByteArray(self->readAllUtf8String());
}

//  QByteArray QCborStreamReader::readAllByteArray()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN17QCborStreamReader16readAllByteArrayEv(
    QCborStreamReader *self) {
  return new QByteArray(self->readAllByteArray());
}

//  bool QCborStreamReader::_enterContainer_helper()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader22_enterContainer_helperEv(
    QCborStreamReader *self) {
  return self->_enterContainer_helper();
}

//  qsizetype QCborStreamReader::_currentStringChunkSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QCborStreamReader23_currentStringChunkSizeEv(
    const QCborStreamReader *self) {
  return self->_currentStringChunkSize();
}

//  bool QCborStreamReader::_readAndAppendToString_helper(QString &a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader29_readAndAppendToString_helperER7QString(
    QCborStreamReader *self,
    QString *a0) {
  return self->_readAndAppendToString_helper(*a0);
}

//  bool QCborStreamReader::_readAndAppendToUtf8String_helper(QByteArray &a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader33_readAndAppendToUtf8String_helperER10QByteArray(
    QCborStreamReader *self,
    QByteArray *a0) {
  return self->_readAndAppendToUtf8String_helper(*a0);
}

//  bool QCborStreamReader::_readAndAppendToByteArray_helper(QByteArray &a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QCborStreamReader32_readAndAppendToByteArray_helperER10QByteArray(
    QCborStreamReader *self,
    QByteArray *a0) {
  return self->_readAndAppendToByteArray_helper(*a0);
}

#endif  // QT_CONFIG(cborstreamreader)
#endif  // QT_CONFIG(cborstreamreader)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cborstreamreader)
#if QT_CONFIG(cborstreamreader)

//  reads the data member quint64 QCborStreamReader::value64
extern "C" Q_DECL_EXPORT
quint64 ritual_get_17QCborStreamReader7value64(QCborStreamReader *self) {
  return self->value64;
}

//  writes the data member quint64 QCborStreamReader::value64
extern "C" Q_DECL_EXPORT
void ritual_set_17QCborStreamReader7value64(
    QCborStreamReader *self,
    quint64 value) {
  self->value64 = value;
}

//  reads the data member quint8 QCborStreamReader::type_
extern "C" Q_DECL_EXPORT
quint8 ritual_get_17QCborStreamReader5type_(QCborStreamReader *self) {
  return self->type_;
}

//  writes the data member quint8 QCborStreamReader::type_
extern "C" Q_DECL_EXPORT
void ritual_set_17QCborStreamReader5type_(
    QCborStreamReader *self,
    quint8 value) {
  self->type_ = value;
}

#endif  // QT_CONFIG(cborstreamreader)
#endif  // QT_CONFIG(cborstreamreader)

//  Added by hand on 2026-12-06, for QCborStreamReader.readString,
//  readUtf8String, readByteArray, their three '_helper' functions and
//  readStringChunk. Each gives Qt's struct template
//  'QCborStreamReader::StringResult<Container>', which the generated
//  ritual named without the class it is declared in. These name it in
//  full and hand its two members over apart: 'data' is moved into the
//  object at 'data' (a QString or a QByteArray Python made) or, for
//  readStringChunk, given back, and 'status' is given back or written
//  at 'status'. Each calls the very function of Qt.

#if QT_CONFIG(cborstreamreader)

extern "C" Q_DECL_EXPORT
int ritual_cute_cbor_read_string(QCborStreamReader *self, QString *data) {
  QCborStreamReader::StringResult<QString> result = self->readString();
  *data = std::move(result.data);
  return int(result.status);
}

extern "C" Q_DECL_EXPORT
int ritual_cute_cbor_read_utf8_string(
    QCborStreamReader *self,
    QByteArray *data) {
  QCborStreamReader::StringResult<QByteArray> result =
      self->readUtf8String();
  *data = std::move(result.data);
  return int(result.status);
}

extern "C" Q_DECL_EXPORT
int ritual_cute_cbor_read_byte_array(
    QCborStreamReader *self,
    QByteArray *data) {
  QCborStreamReader::StringResult<QByteArray> result =
      self->readByteArray();
  *data = std::move(result.data);
  return int(result.status);
}

extern "C" Q_DECL_EXPORT
int ritual_cute_cbor_read_string_helper(
    QCborStreamReader *self,
    QString *data) {
  QCborStreamReader::StringResult<QString> result =
      self->_readString_helper();
  *data = std::move(result.data);
  return int(result.status);
}

extern "C" Q_DECL_EXPORT
int ritual_cute_cbor_read_utf8_string_helper(
    QCborStreamReader *self,
    QByteArray *data) {
  QCborStreamReader::StringResult<QByteArray> result =
      self->_readUtf8String_helper();
  *data = std::move(result.data);
  return int(result.status);
}

extern "C" Q_DECL_EXPORT
int ritual_cute_cbor_read_byte_array_helper(
    QCborStreamReader *self,
    QByteArray *data) {
  QCborStreamReader::StringResult<QByteArray> result =
      self->_readByteArray_helper();
  *data = std::move(result.data);
  return int(result.status);
}

extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_cbor_read_string_chunk(
    QCborStreamReader *self,
    char *ptr,
    qsizetype maxlen,
    int *status) {
  QCborStreamReader::StringResult<qsizetype> result =
      self->readStringChunk(ptr, maxlen);
  *status = int(result.status);
  return result.data;
}

#endif  // QT_CONFIG(cborstreamreader)

//  Added by hand on 2026-12-06, for QCborStreamReader.preparse: Qt's
//  'void QCborStreamReader::preparse()', which Qt's source defines
//  'inline' in qcborstreamreader.cpp, so Qt's library has no name for
//  it. Its code reads the reader's private data, the class
//  QCborStreamReaderPrivate, which that file declares and no header
//  has, and the parser of TinyCBOR inside it, whose header cbor.h Qt
//  does not ship ('cbor_value_get_type' was undeclared). So the three
//  are declared here once more, member for member as qcborstreamreader.cpp
//  and Qt's 3rdparty/tinycbor/src/cbor.h declare them, which gives them
//  the layout the compiler gave Qt's, on each system: CuteCborParser
//  for CborParser, CuteCborValue for CborValue and
//  CuteCborStreamReaderPrivate for QCborStreamReaderPrivate. Then
//  cuteCborPreparse is Qt's preparse line for line, with TinyCBOR's
//  inline functions written out: cbor_value_get_type is the member
//  'type'; cbor_value_is_negative_integer an integer with the flag
//  CborIteratorFlag_NegativeInteger (0x04); _cbor_value_extract_int64_helper
//  the member 'extra', or, with the flag
//  CborIteratorFlag_IntegerValueTooLarge (0x02), the 4 bytes, or with
//  CborIteratorFlag_IntegerValueIs64Bit (0x01) the 8 bytes, after the
//  first, big-endian, read where Qt's reader reads them
//  (qt_cbor_decoder_read: the buffer from bufferStart on). The numbers
//  of TinyCBOR's CborType: CborIntegerType 0x00, CborSimpleType 0xe0,
//  CborBooleanType 0xf5, CborNullType 0xf6, CborUndefinedType 0xf7,
//  CborInvalidType 0xff.

#if QT_CONFIG(cborstreamreader)

namespace {

struct CuteCborParser {
  union {
    const uchar *end;
    const void *ops;
  } source;
  int flags;
};

struct CuteCborValue {
  const CuteCborParser *parser;
  union {
    const uchar *ptr;
    void *token;
  } source;
  quint32 remaining;
  quint16 extra;
  quint8 type;
  quint8 flags;
};

struct CuteCborStreamReaderPrivate {
  QIODevice *device;
  QByteArray buffer;
  QStack<CuteCborValue> containerStack;
  CuteCborParser parser;
  CuteCborValue currentElement;
  QCborError lastError;
  QByteArray::size_type bufferStart;
  bool corrupt;
};

//  Gives false, and changes nothing, where Qt's lines would read bytes
//  the reader's buffer does not hold, which Qt's reader asserts they do
//  (Q_ASSERT in qt_cbor_decoder_read and QByteArray::at): only where
//  preparse is called in the middle of a string, where Qt never calls
//  it, as after one chunk of a string longer than 65535 bytes.
bool cuteCborPreparse(QCborStreamReader *self) {
  auto *d = reinterpret_cast<CuteCborStreamReaderPrivate *>(self->d.get());
  if (self->lastError() == QCborError::NoError) {
    const CuteCborValue &element = d->currentElement;
    QByteArray::size_type need = 0;
    if (element.type == 0xf5 || element.type == 0xf6
        || element.type == 0xf7)
      need = 1;
    else if (element.type != 0xff && (element.flags & 0x02))
      need = (element.flags & 0x01) ? 9 : 5;
    if (need && d->buffer.size() - d->bufferStart < need)
      return false;

    self->type_ = d->currentElement.type;

    if (self->type_ == 0xff) {
      // We may have reached the end.
      if (d->device && d->containerStack.isEmpty()) {
        d->buffer.clear();
        if (d->bufferStart)
          d->device->skip(d->bufferStart);
        d->bufferStart = 0;
      }
    } else {
      d->lastError = {};
      // Undo the type mapping that TinyCBOR does (we have an explicit
      // type for negative integer and we don't have separate types for
      // Boolean, Null and Undefined).
      if (self->type_ == 0xf5 || self->type_ == 0xf6
          || self->type_ == 0xf7) {
        self->type_ = 0xe0;
        self->value64 = quint8(d->buffer.at(d->bufferStart)) - 0xe0;
      } else {
        const CuteCborValue &it = d->currentElement;
        if (!(it.flags & 0x02)) {
          self->value64 = it.extra;
        } else {
          const char *at = d->buffer.constBegin() + d->bufferStart + 1;
          if (it.flags & 0x01)
            self->value64 = qFromBigEndian<quint64>(at);
          else
            self->value64 = qFromBigEndian<quint32>(at);
        }

        if (it.type == 0x00 && (it.flags & 0x04))
          self->type_ = quint8(QCborStreamReader::NegativeInteger);
      }
    }
  } else {
    self->type_ = QCborStreamReader::Invalid;
  }
  return true;
}

}  // namespace

extern "C" Q_DECL_EXPORT
bool ritual_cute_cbor_preparse(QCborStreamReader *self) {
  return cuteCborPreparse(self);
}

#endif  // QT_CONFIG(cborstreamreader)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(cborstreamreader)
#if QT_CONFIG(cborstreamreader)

//  the QMetaType of QCborStreamReader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCborStreamReader() {
  return new QMetaType(QMetaType::fromType<QCborStreamReader>());
}

//  the meta-object moc wrote for QCborStreamReader, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCborStreamReader() {
  return &QCborStreamReader::staticMetaObject;
}

#endif  // QT_CONFIG(cborstreamreader)
#endif  // QT_CONFIG(cborstreamreader)
