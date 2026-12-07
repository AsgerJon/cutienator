//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/qopcuabinarydataencoding.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand, instances of templates of the class: 21. Kept
//  as it is when the generator runs again.
//  Edited by hand on 2026-12-06: the 34 rituals named ritual_cute_opc_ua_...
//  at the end of the file, and the '#include' lines they need.
#include <QtOpcUa/qopcuabinarydataencoding.h>
#include <QtCore/qvariant.h>
#include <QtOpcUa/qopcuaapplicationrecorddatatype.h>
#include <QtOpcUa/qopcuaargument.h>
#include <QtOpcUa/qopcuaaxisinformation.h>
#include <QtOpcUa/qopcuacomplexnumber.h>
#include <QtOpcUa/qopcuadatavalue.h>
#include <QtOpcUa/qopcuadiagnosticinfo.h>
#include <QtOpcUa/qopcuadoublecomplexnumber.h>
#include <QtOpcUa/qopcuaenumdefinition.h>
#include <QtOpcUa/qopcuaenumfield.h>
#include <QtOpcUa/qopcuaeuinformation.h>
#include <QtOpcUa/qopcuaexpandednodeid.h>
#include <QtOpcUa/qopcuaextensionobject.h>
#include <QtOpcUa/qopcualocalizedtext.h>
#include <QtOpcUa/qopcuaqualifiedname.h>
#include <QtOpcUa/qopcuarange.h>
#include <QtOpcUa/qopcuastructuredefinition.h>
#include <QtOpcUa/qopcuastructurefield.h>
#include <QtOpcUa/qopcuatype.h>
#include <QtOpcUa/qopcuavariant.h>
#include <QtOpcUa/qopcuaxvalue.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/quuid.h>
#include <cstring>

//  QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(QByteArray *buffer)
extern "C" Q_DECL_EXPORT
QOpcUaBinaryDataEncoding *ritual_ZN24QOpcUaBinaryDataEncodingC1EP10QByteArray(
    QByteArray *buffer) {
  return new QOpcUaBinaryDataEncoding(buffer);
}

//  QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(QOpcUaExtensionObject
//      &object)
extern "C" Q_DECL_EXPORT
QOpcUaBinaryDataEncoding *ritual_ZN24QOpcUaBinaryDataEncodingC1ER21QOpcUaExtensionObject(
    QOpcUaExtensionObject *object) {
  return new QOpcUaBinaryDataEncoding(*object);
}

//  int QOpcUaBinaryDataEncoding::offset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QOpcUaBinaryDataEncoding6offsetEv(
    const QOpcUaBinaryDataEncoding *self) {
  return self->offset();
}

//  void QOpcUaBinaryDataEncoding::setOffset(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpcUaBinaryDataEncoding9setOffsetEi(
    QOpcUaBinaryDataEncoding *self,
    int offset) {
  self->setOffset(offset);
}

//  void QOpcUaBinaryDataEncoding::truncateBufferToOffset()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpcUaBinaryDataEncoding22truncateBufferToOffsetEv(
    QOpcUaBinaryDataEncoding *self) {
  self->truncateBufferToOffset();
}

//  bool QOpcUaBinaryDataEncoding::enoughData(int requiredSize)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding10enoughDataEi(
    QOpcUaBinaryDataEncoding *self,
    int requiredSize) {
  return self->enoughData(requiredSize);
}

//  QOpcUaBinaryDataEncoding::~QOpcUaBinaryDataEncoding()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpcUaBinaryDataEncodingD1Ev(
    QOpcUaBinaryDataEncoding *self) {
  delete self;
}

//  int QOpcUaBinaryDataEncoding::decode<int>(bool &success)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QOpcUaBinaryDataEncoding6decodeIiLN6QOpcUa5TypesE4294967295EEET_Rb(QOpcUaBinaryDataEncoding *self, bool *success) {
  return self->decode<int>(*success);
}

//  double QOpcUaBinaryDataEncoding::decode<double>(bool &success)
extern "C" Q_DECL_EXPORT
double ritual_ZN24QOpcUaBinaryDataEncoding6decodeIdLN6QOpcUa5TypesE4294967295EEET_Rb(QOpcUaBinaryDataEncoding *self, bool *success) {
  return self->decode<double>(*success);
}

//  bool QOpcUaBinaryDataEncoding::decode<bool>(bool &success)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding6decodeIbLN6QOpcUa5TypesE4294967295EEET_Rb(QOpcUaBinaryDataEncoding *self, bool *success) {
  return self->decode<bool>(*success);
}

//  QString QOpcUaBinaryDataEncoding::decode<QString>(bool &success)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QOpcUaBinaryDataEncoding6decodeI7QStringLN6QOpcUa5TypesE4294967295EEET_Rb(QOpcUaBinaryDataEncoding *self, bool *success) {
  return new QString(self->decode<QString>(*success));
}

//  QByteArray QOpcUaBinaryDataEncoding::decode<QByteArray>(bool &success)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN24QOpcUaBinaryDataEncoding6decodeI10QByteArrayLN6QOpcUa5TypesE4294967295EEET_Rb(QOpcUaBinaryDataEncoding *self, bool *success) {
  return new QByteArray(self->decode<QByteArray>(*success));
}

//  bool QOpcUaBinaryDataEncoding::encode<int>(const int &src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding6encodeIiLN6QOpcUa5TypesE4294967295EEEbRKT_(QOpcUaBinaryDataEncoding *self, int src) {
  return self->encode<int>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<double>(const double &src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding6encodeIdLN6QOpcUa5TypesE4294967295EEEbRKT_(QOpcUaBinaryDataEncoding *self, double src) {
  return self->encode<double>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<bool>(const bool &src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding6encodeIbLN6QOpcUa5TypesE4294967295EEEbRKT_(QOpcUaBinaryDataEncoding *self, bool src) {
  return self->encode<bool>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<QString>(const QString &src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding6encodeI7QStringLN6QOpcUa5TypesE4294967295EEEbRKT_(QOpcUaBinaryDataEncoding *self, const QString *src) {
  return self->encode<QString>(*src);
}

//  bool QOpcUaBinaryDataEncoding::encode<QByteArray>(const QByteArray &src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding6encodeI10QByteArrayLN6QOpcUa5TypesE4294967295EEEbRKT_(QOpcUaBinaryDataEncoding *self, const QByteArray *src) {
  return self->encode<QByteArray>(*src);
}

//  QVariant QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar<int>(
//          bool isArray, bool &success)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN24QOpcUaBinaryDataEncoding24decodeValueArrayOrScalarIiLN6QOpcUa5TypesE4294967295EEE8QVariantbRb(QOpcUaBinaryDataEncoding *self, bool isArray,
    bool *success) {
  return new QVariant(
      self->decodeValueArrayOrScalar<int>(isArray, *success));
}

//  QVariant QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar<double>(
//          bool isArray, bool &success)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN24QOpcUaBinaryDataEncoding24decodeValueArrayOrScalarIdLN6QOpcUa5TypesE4294967295EEE8QVariantbRb(QOpcUaBinaryDataEncoding *self, bool isArray,
    bool *success) {
  return new QVariant(
      self->decodeValueArrayOrScalar<double>(isArray, *success));
}

//  QVariant QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar<bool>(
//          bool isArray, bool &success)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN24QOpcUaBinaryDataEncoding24decodeValueArrayOrScalarIbLN6QOpcUa5TypesE4294967295EEE8QVariantbRb(QOpcUaBinaryDataEncoding *self, bool isArray,
    bool *success) {
  return new QVariant(
      self->decodeValueArrayOrScalar<bool>(isArray, *success));
}

//  QVariant QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar<QString>(
//          bool isArray, bool &success)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN24QOpcUaBinaryDataEncoding24decodeValueArrayOrScalarI7QStringLN6QOpcUa5TypesE4294967295EEE8QVariantbRb(QOpcUaBinaryDataEncoding *self, bool isArray,
    bool *success) {
  return new QVariant(
      self->decodeValueArrayOrScalar<QString>(isArray, *success));
}

//  bool QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar<int>(
//          const QOpcUaVariant &var)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding24encodeValueArrayOrScalarIiLN6QOpcUa5TypesE4294967295EEEbRK13QOpcUaVariant(QOpcUaBinaryDataEncoding *self, const QOpcUaVariant *var) {
  return self->encodeValueArrayOrScalar<int>(*var);
}

//  bool QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar<double>(
//          const QOpcUaVariant &var)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding24encodeValueArrayOrScalarIdLN6QOpcUa5TypesE4294967295EEEbRK13QOpcUaVariant(QOpcUaBinaryDataEncoding *self, const QOpcUaVariant *var) {
  return self->encodeValueArrayOrScalar<double>(*var);
}

//  bool QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar<bool>(
//          const QOpcUaVariant &var)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding24encodeValueArrayOrScalarIbLN6QOpcUa5TypesE4294967295EEEbRK13QOpcUaVariant(QOpcUaBinaryDataEncoding *self, const QOpcUaVariant *var) {
  return self->encodeValueArrayOrScalar<bool>(*var);
}

//  bool QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar<QString>(
//          const QOpcUaVariant &var)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpcUaBinaryDataEncoding24encodeValueArrayOrScalarI7QStringLN6QOpcUa5TypesE4294967295EEEbRK13QOpcUaVariant(QOpcUaBinaryDataEncoding *self, const QOpcUaVariant *var) {
  return self->encodeValueArrayOrScalar<QString>(*var);
}

//  int QOpcUaBinaryDataEncoding::upperBound<int>()
extern "C" Q_DECL_EXPORT
int ritual_ZN24QOpcUaBinaryDataEncoding10upperBoundIiEET_v(QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<int>();
}

//  unsigned int QOpcUaBinaryDataEncoding::upperBound<unsigned int>()
extern "C" Q_DECL_EXPORT
unsigned int ritual_ZN24QOpcUaBinaryDataEncoding10upperBoundIjEET_v(QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<unsigned int>();
}

//  long long QOpcUaBinaryDataEncoding::upperBound<long long>()
extern "C" Q_DECL_EXPORT
long long ritual_ZN24QOpcUaBinaryDataEncoding10upperBoundIxEET_v(QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<long long>();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOpcUaBinaryDataEncoding::QOpcUaBinaryDataEncoding(const
//      QOpcUaBinaryDataEncoding &other)
extern "C" Q_DECL_EXPORT
QOpcUaBinaryDataEncoding *ritual_ZN24QOpcUaBinaryDataEncodingC1ERKS_(
    const QOpcUaBinaryDataEncoding *other) {
  return new QOpcUaBinaryDataEncoding(*other);
}

//  reads the data member QByteArray * QOpcUaBinaryDataEncoding::m_data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_24QOpcUaBinaryDataEncoding6m_data(
    QOpcUaBinaryDataEncoding *self) {
  return self->m_data;
}

//  writes the data member QByteArray * QOpcUaBinaryDataEncoding::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpcUaBinaryDataEncoding6m_data(
    QOpcUaBinaryDataEncoding *self,
    QByteArray *value) {
  self->m_data = value;
}

//  reads the data member int QOpcUaBinaryDataEncoding::m_offset
extern "C" Q_DECL_EXPORT
int ritual_get_24QOpcUaBinaryDataEncoding8m_offset(
    QOpcUaBinaryDataEncoding *self) {
  return self->m_offset;
}

//  writes the data member int QOpcUaBinaryDataEncoding::m_offset
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpcUaBinaryDataEncoding8m_offset(
    QOpcUaBinaryDataEncoding *self,
    int value) {
  self->m_offset = value;
}

//  Written by hand on 2026-12-06, for the cute functions 'decode',
//  'encode', 'decodeArray', 'encodeArray', 'decodeValueArrayOrScalar',
//  'encodeValueArrayOrScalar' and 'upperBound' written by hand: Qt's
//  templates for the types Qt's own table of the class names and the
//  rituals of 2026-11-25 above do not cover. A template is code only for
//  the types the compiler is shown, so each type is written out here.
//  A number crosses as it is, so each number has rituals of its own. An
//  object crosses by its address whatever its class, so the rituals of
//  objects, of lists and of the two helpers serve every type: Python
//  says which, by what C++ writes between the angle brackets, as
//  "QOpcUaRange" or "QString, QOpcUa::Types::NodeId", and the ritual
//  calls Qt's template for that type. For a type it does not know, which
//  the cute function never asks for, a ritual gives no address, or -1
//  where it says whether Qt encoded.

//  qint8 QOpcUaBinaryDataEncoding::decode<qint8>(bool &success)
extern "C" Q_DECL_EXPORT
qint8 ritual_cute_opc_ua_decode_qint8(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<qint8>(*success);
}

//  quint8 QOpcUaBinaryDataEncoding::decode<quint8>(bool &success)
extern "C" Q_DECL_EXPORT
quint8 ritual_cute_opc_ua_decode_quint8(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<quint8>(*success);
}

//  qint16 QOpcUaBinaryDataEncoding::decode<qint16>(bool &success)
extern "C" Q_DECL_EXPORT
qint16 ritual_cute_opc_ua_decode_qint16(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<qint16>(*success);
}

//  quint16 QOpcUaBinaryDataEncoding::decode<quint16>(bool &success)
extern "C" Q_DECL_EXPORT
quint16 ritual_cute_opc_ua_decode_quint16(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<quint16>(*success);
}

//  quint32 QOpcUaBinaryDataEncoding::decode<quint32>(bool &success)
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_opc_ua_decode_quint32(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<quint32>(*success);
}

//  qint64 QOpcUaBinaryDataEncoding::decode<qint64>(bool &success)
extern "C" Q_DECL_EXPORT
qint64 ritual_cute_opc_ua_decode_qint64(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<qint64>(*success);
}

//  quint64 QOpcUaBinaryDataEncoding::decode<quint64>(bool &success)
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_opc_ua_decode_quint64(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<quint64>(*success);
}

//  float QOpcUaBinaryDataEncoding::decode<float>(bool &success)
extern "C" Q_DECL_EXPORT
float ritual_cute_opc_ua_decode_float(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return self->decode<float>(*success);
}

//  QOpcUa::UaStatusCode
//      QOpcUaBinaryDataEncoding::decode<QOpcUa::UaStatusCode>(
//      bool &success): the code crosses as the number it is.
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_opc_ua_decode_status_code(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return static_cast<quint32>(
      self->decode<QOpcUa::UaStatusCode>(*success));
}

//  QString QOpcUaBinaryDataEncoding::decode<QString,
//      QOpcUa::Types::NodeId>(bool &success)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_opc_ua_decode_node_id(
    QOpcUaBinaryDataEncoding *self,
    bool *success) {
  return new QString(
      self->decode<QString, QOpcUa::Types::NodeId>(*success));
}

//  bool QOpcUaBinaryDataEncoding::encode<qint8>(const qint8 &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_qint8(
    QOpcUaBinaryDataEncoding *self,
    qint8 src) {
  return self->encode<qint8>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<quint8>(const quint8 &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_quint8(
    QOpcUaBinaryDataEncoding *self,
    quint8 src) {
  return self->encode<quint8>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<qint16>(const qint16 &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_qint16(
    QOpcUaBinaryDataEncoding *self,
    qint16 src) {
  return self->encode<qint16>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<quint16>(const quint16 &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_quint16(
    QOpcUaBinaryDataEncoding *self,
    quint16 src) {
  return self->encode<quint16>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<quint32>(const quint32 &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_quint32(
    QOpcUaBinaryDataEncoding *self,
    quint32 src) {
  return self->encode<quint32>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<qint64>(const qint64 &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_qint64(
    QOpcUaBinaryDataEncoding *self,
    qint64 src) {
  return self->encode<qint64>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<quint64>(const quint64 &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_quint64(
    QOpcUaBinaryDataEncoding *self,
    quint64 src) {
  return self->encode<quint64>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<float>(const float &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_float(
    QOpcUaBinaryDataEncoding *self,
    float src) {
  return self->encode<float>(src);
}

//  bool QOpcUaBinaryDataEncoding::encode<QOpcUa::UaStatusCode>(
//      const QOpcUa::UaStatusCode &src): the code crosses as the number
//      it is.
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_status_code(
    QOpcUaBinaryDataEncoding *self,
    quint32 src) {
  return self->encode<QOpcUa::UaStatusCode>(
      static_cast<QOpcUa::UaStatusCode>(src));
}

//  bool QOpcUaBinaryDataEncoding::encode<QString, QOpcUa::Types::NodeId>(
//      const QString &src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_encode_node_id(
    QOpcUaBinaryDataEncoding *self,
    const QString *src) {
  return self->encode<QString, QOpcUa::Types::NodeId>(*src);
}

//  bool QOpcUaBinaryDataEncoding::upperBound<bool>()
extern "C" Q_DECL_EXPORT
bool ritual_cute_opc_ua_upper_bound_bool(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<bool>();
}

//  qint8 QOpcUaBinaryDataEncoding::upperBound<qint8>()
extern "C" Q_DECL_EXPORT
qint8 ritual_cute_opc_ua_upper_bound_qint8(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<qint8>();
}

//  quint8 QOpcUaBinaryDataEncoding::upperBound<quint8>()
extern "C" Q_DECL_EXPORT
quint8 ritual_cute_opc_ua_upper_bound_quint8(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<quint8>();
}

//  qint16 QOpcUaBinaryDataEncoding::upperBound<qint16>()
extern "C" Q_DECL_EXPORT
qint16 ritual_cute_opc_ua_upper_bound_qint16(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<qint16>();
}

//  quint16 QOpcUaBinaryDataEncoding::upperBound<quint16>()
extern "C" Q_DECL_EXPORT
quint16 ritual_cute_opc_ua_upper_bound_quint16(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<quint16>();
}

//  quint64 QOpcUaBinaryDataEncoding::upperBound<quint64>()
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_opc_ua_upper_bound_quint64(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<quint64>();
}

//  float QOpcUaBinaryDataEncoding::upperBound<float>()
extern "C" Q_DECL_EXPORT
float ritual_cute_opc_ua_upper_bound_float(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<float>();
}

//  double QOpcUaBinaryDataEncoding::upperBound<double>()
extern "C" Q_DECL_EXPORT
double ritual_cute_opc_ua_upper_bound_double(
    QOpcUaBinaryDataEncoding *self) {
  return self->upperBound<double>();
}

//  T QOpcUaBinaryDataEncoding::decode<T>(bool &success) for a T that is
//      a class: a copy of what Qt decoded, which Python owns.
extern "C" Q_DECL_EXPORT
void *ritual_cute_opc_ua_decode_object(
    QOpcUaBinaryDataEncoding *self,
    const char *type,
    bool *success) {
  if (!std::strcmp(type, "QUuid"))
    return new QUuid(self->decode<QUuid>(*success));
  if (!std::strcmp(type, "QDateTime"))
    return new QDateTime(self->decode<QDateTime>(*success));
  if (!std::strcmp(type, "QOpcUaQualifiedName"))
    return new QOpcUaQualifiedName(
        self->decode<QOpcUaQualifiedName>(*success));
  if (!std::strcmp(type, "QOpcUaLocalizedText"))
    return new QOpcUaLocalizedText(
        self->decode<QOpcUaLocalizedText>(*success));
  if (!std::strcmp(type, "QOpcUaEUInformation"))
    return new QOpcUaEUInformation(
        self->decode<QOpcUaEUInformation>(*success));
  if (!std::strcmp(type, "QOpcUaRange"))
    return new QOpcUaRange(self->decode<QOpcUaRange>(*success));
  if (!std::strcmp(type, "QOpcUaComplexNumber"))
    return new QOpcUaComplexNumber(
        self->decode<QOpcUaComplexNumber>(*success));
  if (!std::strcmp(type, "QOpcUaDoubleComplexNumber"))
    return new QOpcUaDoubleComplexNumber(
        self->decode<QOpcUaDoubleComplexNumber>(*success));
  if (!std::strcmp(type, "QOpcUaAxisInformation"))
    return new QOpcUaAxisInformation(
        self->decode<QOpcUaAxisInformation>(*success));
  if (!std::strcmp(type, "QOpcUaXValue"))
    return new QOpcUaXValue(self->decode<QOpcUaXValue>(*success));
  if (!std::strcmp(type, "QOpcUaExpandedNodeId"))
    return new QOpcUaExpandedNodeId(
        self->decode<QOpcUaExpandedNodeId>(*success));
  if (!std::strcmp(type, "QOpcUaExtensionObject"))
    return new QOpcUaExtensionObject(
        self->decode<QOpcUaExtensionObject>(*success));
  if (!std::strcmp(type, "QOpcUaArgument"))
    return new QOpcUaArgument(self->decode<QOpcUaArgument>(*success));
  if (!std::strcmp(type, "QOpcUaApplicationRecordDataType"))
    return new QOpcUaApplicationRecordDataType(
        self->decode<QOpcUaApplicationRecordDataType>(*success));
  if (!std::strcmp(type, "QOpcUaStructureField"))
    return new QOpcUaStructureField(
        self->decode<QOpcUaStructureField>(*success));
  if (!std::strcmp(type, "QOpcUaStructureDefinition"))
    return new QOpcUaStructureDefinition(
        self->decode<QOpcUaStructureDefinition>(*success));
  if (!std::strcmp(type, "QOpcUaEnumField"))
    return new QOpcUaEnumField(self->decode<QOpcUaEnumField>(*success));
  if (!std::strcmp(type, "QOpcUaEnumDefinition"))
    return new QOpcUaEnumDefinition(
        self->decode<QOpcUaEnumDefinition>(*success));
  if (!std::strcmp(type, "QOpcUaDiagnosticInfo"))
    return new QOpcUaDiagnosticInfo(
        self->decode<QOpcUaDiagnosticInfo>(*success));
  if (!std::strcmp(type, "QOpcUaVariant"))
    return new QOpcUaVariant(self->decode<QOpcUaVariant>(*success));
  if (!std::strcmp(type, "QOpcUaDataValue"))
    return new QOpcUaDataValue(self->decode<QOpcUaDataValue>(*success));
  return nullptr;
}

//  bool QOpcUaBinaryDataEncoding::encode<T>(const T &src) for a T that
//      is a class: 1 or 0 for what Qt said.
extern "C" Q_DECL_EXPORT
int ritual_cute_opc_ua_encode_object(
    QOpcUaBinaryDataEncoding *self,
    const char *type,
    const void *src) {
  if (!std::strcmp(type, "QUuid"))
    return self->encode<QUuid>(*static_cast<const QUuid *>(src));
  if (!std::strcmp(type, "QDateTime"))
    return self->encode<QDateTime>(*static_cast<const QDateTime *>(src));
  if (!std::strcmp(type, "QOpcUaQualifiedName"))
    return self->encode<QOpcUaQualifiedName>(
        *static_cast<const QOpcUaQualifiedName *>(src));
  if (!std::strcmp(type, "QOpcUaLocalizedText"))
    return self->encode<QOpcUaLocalizedText>(
        *static_cast<const QOpcUaLocalizedText *>(src));
  if (!std::strcmp(type, "QOpcUaEUInformation"))
    return self->encode<QOpcUaEUInformation>(
        *static_cast<const QOpcUaEUInformation *>(src));
  if (!std::strcmp(type, "QOpcUaRange"))
    return self->encode<QOpcUaRange>(*static_cast<const QOpcUaRange *>(src));
  if (!std::strcmp(type, "QOpcUaComplexNumber"))
    return self->encode<QOpcUaComplexNumber>(
        *static_cast<const QOpcUaComplexNumber *>(src));
  if (!std::strcmp(type, "QOpcUaDoubleComplexNumber"))
    return self->encode<QOpcUaDoubleComplexNumber>(
        *static_cast<const QOpcUaDoubleComplexNumber *>(src));
  if (!std::strcmp(type, "QOpcUaAxisInformation"))
    return self->encode<QOpcUaAxisInformation>(
        *static_cast<const QOpcUaAxisInformation *>(src));
  if (!std::strcmp(type, "QOpcUaXValue"))
    return self->encode<QOpcUaXValue>(
        *static_cast<const QOpcUaXValue *>(src));
  if (!std::strcmp(type, "QOpcUaExpandedNodeId"))
    return self->encode<QOpcUaExpandedNodeId>(
        *static_cast<const QOpcUaExpandedNodeId *>(src));
  if (!std::strcmp(type, "QOpcUaExtensionObject"))
    return self->encode<QOpcUaExtensionObject>(
        *static_cast<const QOpcUaExtensionObject *>(src));
  if (!std::strcmp(type, "QOpcUaArgument"))
    return self->encode<QOpcUaArgument>(
        *static_cast<const QOpcUaArgument *>(src));
  if (!std::strcmp(type, "QOpcUaApplicationRecordDataType"))
    return self->encode<QOpcUaApplicationRecordDataType>(
        *static_cast<const QOpcUaApplicationRecordDataType *>(src));
  if (!std::strcmp(type, "QOpcUaStructureField"))
    return self->encode<QOpcUaStructureField>(
        *static_cast<const QOpcUaStructureField *>(src));
  if (!std::strcmp(type, "QOpcUaStructureDefinition"))
    return self->encode<QOpcUaStructureDefinition>(
        *static_cast<const QOpcUaStructureDefinition *>(src));
  if (!std::strcmp(type, "QOpcUaEnumField"))
    return self->encode<QOpcUaEnumField>(
        *static_cast<const QOpcUaEnumField *>(src));
  if (!std::strcmp(type, "QOpcUaEnumDefinition"))
    return self->encode<QOpcUaEnumDefinition>(
        *static_cast<const QOpcUaEnumDefinition *>(src));
  if (!std::strcmp(type, "QOpcUaDiagnosticInfo"))
    return self->encode<QOpcUaDiagnosticInfo>(
        *static_cast<const QOpcUaDiagnosticInfo *>(src));
  if (!std::strcmp(type, "QOpcUaVariant"))
    return self->encode<QOpcUaVariant>(
        *static_cast<const QOpcUaVariant *>(src));
  if (!std::strcmp(type, "QOpcUaDataValue"))
    return self->encode<QOpcUaDataValue>(
        *static_cast<const QOpcUaDataValue *>(src));
  return -1;
}

//  QList<T> QOpcUaBinaryDataEncoding::decodeArray<T, OVERLAY>(
//      bool &success): a copy of the list Qt decoded, which Python owns.
extern "C" Q_DECL_EXPORT
void *ritual_cute_opc_ua_decode_array(
    QOpcUaBinaryDataEncoding *self,
    const char *type,
    bool *success) {
  if (!std::strcmp(type, "bool"))
    return new QList<bool>(self->decodeArray<bool>(*success));
  if (!std::strcmp(type, "qint8"))
    return new QList<qint8>(self->decodeArray<qint8>(*success));
  if (!std::strcmp(type, "quint8"))
    return new QList<quint8>(self->decodeArray<quint8>(*success));
  if (!std::strcmp(type, "qint16"))
    return new QList<qint16>(self->decodeArray<qint16>(*success));
  if (!std::strcmp(type, "quint16"))
    return new QList<quint16>(self->decodeArray<quint16>(*success));
  if (!std::strcmp(type, "qint32"))
    return new QList<qint32>(self->decodeArray<qint32>(*success));
  if (!std::strcmp(type, "quint32"))
    return new QList<quint32>(self->decodeArray<quint32>(*success));
  if (!std::strcmp(type, "qint64"))
    return new QList<qint64>(self->decodeArray<qint64>(*success));
  if (!std::strcmp(type, "quint64"))
    return new QList<quint64>(self->decodeArray<quint64>(*success));
  if (!std::strcmp(type, "float"))
    return new QList<float>(self->decodeArray<float>(*success));
  if (!std::strcmp(type, "double"))
    return new QList<double>(self->decodeArray<double>(*success));
  if (!std::strcmp(type, "QString"))
    return new QList<QString>(self->decodeArray<QString>(*success));
  if (!std::strcmp(type, "QString, QOpcUa::Types::NodeId"))
    return new QList<QString>(
        self->decodeArray<QString, QOpcUa::Types::NodeId>(*success));
  if (!std::strcmp(type, "QByteArray"))
    return new QList<QByteArray>(self->decodeArray<QByteArray>(*success));
  if (!std::strcmp(type, "QOpcUa::UaStatusCode"))
    return new QList<QOpcUa::UaStatusCode>(
        self->decodeArray<QOpcUa::UaStatusCode>(*success));
  if (!std::strcmp(type, "QUuid"))
    return new QList<QUuid>(self->decodeArray<QUuid>(*success));
  if (!std::strcmp(type, "QDateTime"))
    return new QList<QDateTime>(self->decodeArray<QDateTime>(*success));
  if (!std::strcmp(type, "QOpcUaQualifiedName"))
    return new QList<QOpcUaQualifiedName>(
        self->decodeArray<QOpcUaQualifiedName>(*success));
  if (!std::strcmp(type, "QOpcUaLocalizedText"))
    return new QList<QOpcUaLocalizedText>(
        self->decodeArray<QOpcUaLocalizedText>(*success));
  if (!std::strcmp(type, "QOpcUaEUInformation"))
    return new QList<QOpcUaEUInformation>(
        self->decodeArray<QOpcUaEUInformation>(*success));
  if (!std::strcmp(type, "QOpcUaRange"))
    return new QList<QOpcUaRange>(self->decodeArray<QOpcUaRange>(*success));
  if (!std::strcmp(type, "QOpcUaComplexNumber"))
    return new QList<QOpcUaComplexNumber>(
        self->decodeArray<QOpcUaComplexNumber>(*success));
  if (!std::strcmp(type, "QOpcUaDoubleComplexNumber"))
    return new QList<QOpcUaDoubleComplexNumber>(
        self->decodeArray<QOpcUaDoubleComplexNumber>(*success));
  if (!std::strcmp(type, "QOpcUaAxisInformation"))
    return new QList<QOpcUaAxisInformation>(
        self->decodeArray<QOpcUaAxisInformation>(*success));
  if (!std::strcmp(type, "QOpcUaXValue"))
    return new QList<QOpcUaXValue>(
        self->decodeArray<QOpcUaXValue>(*success));
  if (!std::strcmp(type, "QOpcUaExpandedNodeId"))
    return new QList<QOpcUaExpandedNodeId>(
        self->decodeArray<QOpcUaExpandedNodeId>(*success));
  if (!std::strcmp(type, "QOpcUaExtensionObject"))
    return new QList<QOpcUaExtensionObject>(
        self->decodeArray<QOpcUaExtensionObject>(*success));
  if (!std::strcmp(type, "QOpcUaArgument"))
    return new QList<QOpcUaArgument>(
        self->decodeArray<QOpcUaArgument>(*success));
  if (!std::strcmp(type, "QOpcUaApplicationRecordDataType"))
    return new QList<QOpcUaApplicationRecordDataType>(
        self->decodeArray<QOpcUaApplicationRecordDataType>(*success));
  if (!std::strcmp(type, "QOpcUaStructureField"))
    return new QList<QOpcUaStructureField>(
        self->decodeArray<QOpcUaStructureField>(*success));
  if (!std::strcmp(type, "QOpcUaStructureDefinition"))
    return new QList<QOpcUaStructureDefinition>(
        self->decodeArray<QOpcUaStructureDefinition>(*success));
  if (!std::strcmp(type, "QOpcUaEnumField"))
    return new QList<QOpcUaEnumField>(
        self->decodeArray<QOpcUaEnumField>(*success));
  if (!std::strcmp(type, "QOpcUaEnumDefinition"))
    return new QList<QOpcUaEnumDefinition>(
        self->decodeArray<QOpcUaEnumDefinition>(*success));
  if (!std::strcmp(type, "QOpcUaDiagnosticInfo"))
    return new QList<QOpcUaDiagnosticInfo>(
        self->decodeArray<QOpcUaDiagnosticInfo>(*success));
  if (!std::strcmp(type, "QOpcUaVariant"))
    return new QList<QOpcUaVariant>(
        self->decodeArray<QOpcUaVariant>(*success));
  if (!std::strcmp(type, "QOpcUaDataValue"))
    return new QList<QOpcUaDataValue>(
        self->decodeArray<QOpcUaDataValue>(*success));
  return nullptr;
}

//  bool QOpcUaBinaryDataEncoding::encodeArray<T, OVERLAY>(
//      const QList<T> &src): 1 or 0 for what Qt said.
extern "C" Q_DECL_EXPORT
int ritual_cute_opc_ua_encode_array(
    QOpcUaBinaryDataEncoding *self,
    const char *type,
    const void *src) {
  if (!std::strcmp(type, "bool"))
    return self->encodeArray<bool>(*static_cast<const QList<bool> *>(src));
  if (!std::strcmp(type, "qint8"))
    return self->encodeArray<qint8>(*static_cast<const QList<qint8> *>(src));
  if (!std::strcmp(type, "quint8"))
    return self->encodeArray<quint8>(
        *static_cast<const QList<quint8> *>(src));
  if (!std::strcmp(type, "qint16"))
    return self->encodeArray<qint16>(
        *static_cast<const QList<qint16> *>(src));
  if (!std::strcmp(type, "quint16"))
    return self->encodeArray<quint16>(
        *static_cast<const QList<quint16> *>(src));
  if (!std::strcmp(type, "qint32"))
    return self->encodeArray<qint32>(
        *static_cast<const QList<qint32> *>(src));
  if (!std::strcmp(type, "quint32"))
    return self->encodeArray<quint32>(
        *static_cast<const QList<quint32> *>(src));
  if (!std::strcmp(type, "qint64"))
    return self->encodeArray<qint64>(
        *static_cast<const QList<qint64> *>(src));
  if (!std::strcmp(type, "quint64"))
    return self->encodeArray<quint64>(
        *static_cast<const QList<quint64> *>(src));
  if (!std::strcmp(type, "float"))
    return self->encodeArray<float>(*static_cast<const QList<float> *>(src));
  if (!std::strcmp(type, "double"))
    return self->encodeArray<double>(
        *static_cast<const QList<double> *>(src));
  if (!std::strcmp(type, "QString"))
    return self->encodeArray<QString>(
        *static_cast<const QList<QString> *>(src));
  if (!std::strcmp(type, "QString, QOpcUa::Types::NodeId"))
    return self->encodeArray<QString, QOpcUa::Types::NodeId>(
        *static_cast<const QList<QString> *>(src));
  if (!std::strcmp(type, "QByteArray"))
    return self->encodeArray<QByteArray>(
        *static_cast<const QList<QByteArray> *>(src));
  if (!std::strcmp(type, "QOpcUa::UaStatusCode"))
    return self->encodeArray<QOpcUa::UaStatusCode>(
        *static_cast<const QList<QOpcUa::UaStatusCode> *>(src));
  if (!std::strcmp(type, "QUuid"))
    return self->encodeArray<QUuid>(*static_cast<const QList<QUuid> *>(src));
  if (!std::strcmp(type, "QDateTime"))
    return self->encodeArray<QDateTime>(
        *static_cast<const QList<QDateTime> *>(src));
  if (!std::strcmp(type, "QOpcUaQualifiedName"))
    return self->encodeArray<QOpcUaQualifiedName>(
        *static_cast<const QList<QOpcUaQualifiedName> *>(src));
  if (!std::strcmp(type, "QOpcUaLocalizedText"))
    return self->encodeArray<QOpcUaLocalizedText>(
        *static_cast<const QList<QOpcUaLocalizedText> *>(src));
  if (!std::strcmp(type, "QOpcUaEUInformation"))
    return self->encodeArray<QOpcUaEUInformation>(
        *static_cast<const QList<QOpcUaEUInformation> *>(src));
  if (!std::strcmp(type, "QOpcUaRange"))
    return self->encodeArray<QOpcUaRange>(
        *static_cast<const QList<QOpcUaRange> *>(src));
  if (!std::strcmp(type, "QOpcUaComplexNumber"))
    return self->encodeArray<QOpcUaComplexNumber>(
        *static_cast<const QList<QOpcUaComplexNumber> *>(src));
  if (!std::strcmp(type, "QOpcUaDoubleComplexNumber"))
    return self->encodeArray<QOpcUaDoubleComplexNumber>(
        *static_cast<const QList<QOpcUaDoubleComplexNumber> *>(src));
  if (!std::strcmp(type, "QOpcUaAxisInformation"))
    return self->encodeArray<QOpcUaAxisInformation>(
        *static_cast<const QList<QOpcUaAxisInformation> *>(src));
  if (!std::strcmp(type, "QOpcUaXValue"))
    return self->encodeArray<QOpcUaXValue>(
        *static_cast<const QList<QOpcUaXValue> *>(src));
  if (!std::strcmp(type, "QOpcUaExpandedNodeId"))
    return self->encodeArray<QOpcUaExpandedNodeId>(
        *static_cast<const QList<QOpcUaExpandedNodeId> *>(src));
  if (!std::strcmp(type, "QOpcUaExtensionObject"))
    return self->encodeArray<QOpcUaExtensionObject>(
        *static_cast<const QList<QOpcUaExtensionObject> *>(src));
  if (!std::strcmp(type, "QOpcUaArgument"))
    return self->encodeArray<QOpcUaArgument>(
        *static_cast<const QList<QOpcUaArgument> *>(src));
  if (!std::strcmp(type, "QOpcUaApplicationRecordDataType"))
    return self->encodeArray<QOpcUaApplicationRecordDataType>(
        *static_cast<const QList<QOpcUaApplicationRecordDataType> *>(src));
  if (!std::strcmp(type, "QOpcUaStructureField"))
    return self->encodeArray<QOpcUaStructureField>(
        *static_cast<const QList<QOpcUaStructureField> *>(src));
  if (!std::strcmp(type, "QOpcUaStructureDefinition"))
    return self->encodeArray<QOpcUaStructureDefinition>(
        *static_cast<const QList<QOpcUaStructureDefinition> *>(src));
  if (!std::strcmp(type, "QOpcUaEnumField"))
    return self->encodeArray<QOpcUaEnumField>(
        *static_cast<const QList<QOpcUaEnumField> *>(src));
  if (!std::strcmp(type, "QOpcUaEnumDefinition"))
    return self->encodeArray<QOpcUaEnumDefinition>(
        *static_cast<const QList<QOpcUaEnumDefinition> *>(src));
  if (!std::strcmp(type, "QOpcUaDiagnosticInfo"))
    return self->encodeArray<QOpcUaDiagnosticInfo>(
        *static_cast<const QList<QOpcUaDiagnosticInfo> *>(src));
  if (!std::strcmp(type, "QOpcUaVariant"))
    return self->encodeArray<QOpcUaVariant>(
        *static_cast<const QList<QOpcUaVariant> *>(src));
  if (!std::strcmp(type, "QOpcUaDataValue"))
    return self->encodeArray<QOpcUaDataValue>(
        *static_cast<const QList<QOpcUaDataValue> *>(src));
  return -1;
}

//  QVariant QOpcUaBinaryDataEncoding::decodeValueArrayOrScalar<T,
//      OVERLAY>(bool isArray, bool &success): a copy of the QVariant Qt
//      made, which Python owns. The rituals of 2026-11-25 above serve
//      qint32 (C++'s 'int'), double, bool and QString.
extern "C" Q_DECL_EXPORT
QVariant *ritual_cute_opc_ua_decode_value_array_or_scalar(
    QOpcUaBinaryDataEncoding *self,
    const char *type,
    bool isArray,
    bool *success) {
  if (!std::strcmp(type, "qint8"))
    return new QVariant(
        self->decodeValueArrayOrScalar<qint8>(isArray, *success));
  if (!std::strcmp(type, "quint8"))
    return new QVariant(
        self->decodeValueArrayOrScalar<quint8>(isArray, *success));
  if (!std::strcmp(type, "qint16"))
    return new QVariant(
        self->decodeValueArrayOrScalar<qint16>(isArray, *success));
  if (!std::strcmp(type, "quint16"))
    return new QVariant(
        self->decodeValueArrayOrScalar<quint16>(isArray, *success));
  if (!std::strcmp(type, "quint32"))
    return new QVariant(
        self->decodeValueArrayOrScalar<quint32>(isArray, *success));
  if (!std::strcmp(type, "qint64"))
    return new QVariant(
        self->decodeValueArrayOrScalar<qint64>(isArray, *success));
  if (!std::strcmp(type, "quint64"))
    return new QVariant(
        self->decodeValueArrayOrScalar<quint64>(isArray, *success));
  if (!std::strcmp(type, "float"))
    return new QVariant(
        self->decodeValueArrayOrScalar<float>(isArray, *success));
  if (!std::strcmp(type, "QString, QOpcUa::Types::NodeId"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QString, QOpcUa::Types::NodeId>(
            isArray, *success));
  if (!std::strcmp(type, "QByteArray"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QByteArray>(isArray, *success));
  if (!std::strcmp(type, "QOpcUa::UaStatusCode"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUa::UaStatusCode>(
            isArray, *success));
  if (!std::strcmp(type, "QUuid"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QUuid>(isArray, *success));
  if (!std::strcmp(type, "QDateTime"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QDateTime>(isArray, *success));
  if (!std::strcmp(type, "QOpcUaQualifiedName"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaQualifiedName>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaLocalizedText"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaLocalizedText>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaEUInformation"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaEUInformation>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaRange"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaRange>(isArray, *success));
  if (!std::strcmp(type, "QOpcUaComplexNumber"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaComplexNumber>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaDoubleComplexNumber"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaDoubleComplexNumber>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaAxisInformation"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaAxisInformation>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaXValue"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaXValue>(isArray, *success));
  if (!std::strcmp(type, "QOpcUaExpandedNodeId"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaExpandedNodeId>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaExtensionObject"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaExtensionObject>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaArgument"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaArgument>(isArray, *success));
  if (!std::strcmp(type, "QOpcUaApplicationRecordDataType"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaApplicationRecordDataType>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaStructureField"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaStructureField>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaStructureDefinition"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaStructureDefinition>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaEnumField"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaEnumField>(isArray, *success));
  if (!std::strcmp(type, "QOpcUaEnumDefinition"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaEnumDefinition>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaDiagnosticInfo"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaDiagnosticInfo>(
            isArray, *success));
  if (!std::strcmp(type, "QOpcUaVariant"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaVariant>(isArray, *success));
  if (!std::strcmp(type, "QOpcUaDataValue"))
    return new QVariant(
        self->decodeValueArrayOrScalar<QOpcUaDataValue>(isArray, *success));
  return nullptr;
}

//  bool QOpcUaBinaryDataEncoding::encodeValueArrayOrScalar<T, OVERLAY>(
//      const QOpcUaVariant &var): 1 or 0 for what Qt said. The rituals
//      of 2026-11-25 above serve qint32 (C++'s 'int'), double, bool and
//      QString.
extern "C" Q_DECL_EXPORT
int ritual_cute_opc_ua_encode_value_array_or_scalar(
    QOpcUaBinaryDataEncoding *self,
    const char *type,
    const QOpcUaVariant *var) {
  if (!std::strcmp(type, "qint8"))
    return self->encodeValueArrayOrScalar<qint8>(*var);
  if (!std::strcmp(type, "quint8"))
    return self->encodeValueArrayOrScalar<quint8>(*var);
  if (!std::strcmp(type, "qint16"))
    return self->encodeValueArrayOrScalar<qint16>(*var);
  if (!std::strcmp(type, "quint16"))
    return self->encodeValueArrayOrScalar<quint16>(*var);
  if (!std::strcmp(type, "quint32"))
    return self->encodeValueArrayOrScalar<quint32>(*var);
  if (!std::strcmp(type, "qint64"))
    return self->encodeValueArrayOrScalar<qint64>(*var);
  if (!std::strcmp(type, "quint64"))
    return self->encodeValueArrayOrScalar<quint64>(*var);
  if (!std::strcmp(type, "float"))
    return self->encodeValueArrayOrScalar<float>(*var);
  if (!std::strcmp(type, "QString, QOpcUa::Types::NodeId"))
    return self->encodeValueArrayOrScalar<
        QString, QOpcUa::Types::NodeId>(*var);
  if (!std::strcmp(type, "QByteArray"))
    return self->encodeValueArrayOrScalar<QByteArray>(*var);
  if (!std::strcmp(type, "QOpcUa::UaStatusCode"))
    return self->encodeValueArrayOrScalar<QOpcUa::UaStatusCode>(*var);
  if (!std::strcmp(type, "QUuid"))
    return self->encodeValueArrayOrScalar<QUuid>(*var);
  if (!std::strcmp(type, "QDateTime"))
    return self->encodeValueArrayOrScalar<QDateTime>(*var);
  if (!std::strcmp(type, "QOpcUaQualifiedName"))
    return self->encodeValueArrayOrScalar<QOpcUaQualifiedName>(*var);
  if (!std::strcmp(type, "QOpcUaLocalizedText"))
    return self->encodeValueArrayOrScalar<QOpcUaLocalizedText>(*var);
  if (!std::strcmp(type, "QOpcUaEUInformation"))
    return self->encodeValueArrayOrScalar<QOpcUaEUInformation>(*var);
  if (!std::strcmp(type, "QOpcUaRange"))
    return self->encodeValueArrayOrScalar<QOpcUaRange>(*var);
  if (!std::strcmp(type, "QOpcUaComplexNumber"))
    return self->encodeValueArrayOrScalar<QOpcUaComplexNumber>(*var);
  if (!std::strcmp(type, "QOpcUaDoubleComplexNumber"))
    return self->encodeValueArrayOrScalar<QOpcUaDoubleComplexNumber>(*var);
  if (!std::strcmp(type, "QOpcUaAxisInformation"))
    return self->encodeValueArrayOrScalar<QOpcUaAxisInformation>(*var);
  if (!std::strcmp(type, "QOpcUaXValue"))
    return self->encodeValueArrayOrScalar<QOpcUaXValue>(*var);
  if (!std::strcmp(type, "QOpcUaExpandedNodeId"))
    return self->encodeValueArrayOrScalar<QOpcUaExpandedNodeId>(*var);
  if (!std::strcmp(type, "QOpcUaExtensionObject"))
    return self->encodeValueArrayOrScalar<QOpcUaExtensionObject>(*var);
  if (!std::strcmp(type, "QOpcUaArgument"))
    return self->encodeValueArrayOrScalar<QOpcUaArgument>(*var);
  if (!std::strcmp(type, "QOpcUaApplicationRecordDataType"))
    return self->encodeValueArrayOrScalar<
        QOpcUaApplicationRecordDataType>(*var);
  if (!std::strcmp(type, "QOpcUaStructureField"))
    return self->encodeValueArrayOrScalar<QOpcUaStructureField>(*var);
  if (!std::strcmp(type, "QOpcUaStructureDefinition"))
    return self->encodeValueArrayOrScalar<QOpcUaStructureDefinition>(*var);
  if (!std::strcmp(type, "QOpcUaEnumField"))
    return self->encodeValueArrayOrScalar<QOpcUaEnumField>(*var);
  if (!std::strcmp(type, "QOpcUaEnumDefinition"))
    return self->encodeValueArrayOrScalar<QOpcUaEnumDefinition>(*var);
  if (!std::strcmp(type, "QOpcUaDiagnosticInfo"))
    return self->encodeValueArrayOrScalar<QOpcUaDiagnosticInfo>(*var);
  if (!std::strcmp(type, "QOpcUaVariant"))
    return self->encodeValueArrayOrScalar<QOpcUaVariant>(*var);
  if (!std::strcmp(type, "QOpcUaDataValue"))
    return self->encodeValueArrayOrScalar<QOpcUaDataValue>(*var);
  return -1;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpcUaBinaryDataEncoding, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaBinaryDataEncoding() {
  return new QMetaType(QMetaType::fromType<QOpcUaBinaryDataEncoding>());
}
