//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qmodbuspdu.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_modbus_pdu_encode_quint8,
//  ritual_cute_modbus_pdu_encode_quint16,
//  ritual_cute_modbus_pdu_encode_list_quint8,
//  ritual_cute_modbus_pdu_encode_list_quint16,
//  ritual_cute_modbus_pdu_decode_quint8 and
//  ritual_cute_modbus_pdu_decode_quint16.
#include <QtSerialBus/qmodbuspdu.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QModbusPdu that Python can take functions over in. Every QModbusPdu
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQModbusPduCall0)(const void *, int, int *);
class CuteQModbusPdu : public QModbusPdu {
public:
  using QModbusPdu::QModbusPdu;
  CuteQModbusPdu(const QModbusPdu & other) : QModbusPdu(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10QModbusPdu15setFunctionCodeENS_12FunctionCodeE")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QModbusPdu::setFunctionCode(FunctionCode code)
  void setFunctionCode(QModbusPdu::FunctionCode code) override {
    if (taken[0]) {
      int handled = 0;
      CuteQModbusPduCall0 call = reinterpret_cast<CuteQModbusPduCall0>(taken[0]);
      call(this, static_cast<int>(code), &handled);
      if (handled) return;
    }
    QModbusPdu::setFunctionCode(code);
  }
};

//  QModbusPdu::QModbusPdu()
extern "C" Q_DECL_EXPORT
QModbusPdu *ritual_ZN10QModbusPduC1Ev() {
  return new CuteQModbusPdu();
}

//  QModbusPdu::~QModbusPdu()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QModbusPduD1Ev(QModbusPdu *self) {
  delete self;
}

//  bool QModbusPdu::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QModbusPdu7isValidEv(const QModbusPdu *self) {
  return self->isValid();
}

//  ExceptionCode QModbusPdu::exceptionCode() const
extern "C" Q_DECL_EXPORT
QModbusPdu::ExceptionCode ritual_ZNK10QModbusPdu13exceptionCodeEv(
    const QModbusPdu *self) {
  return self->exceptionCode();
}

//  bool QModbusPdu::isException() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QModbusPdu11isExceptionEv(const QModbusPdu *self) {
  return self->isException();
}

//  qint16 QModbusPdu::size() const
extern "C" Q_DECL_EXPORT
qint16 ritual_ZNK10QModbusPdu4sizeEv(const QModbusPdu *self) {
  return self->size();
}

//  qint16 QModbusPdu::dataSize() const
extern "C" Q_DECL_EXPORT
qint16 ritual_ZNK10QModbusPdu8dataSizeEv(const QModbusPdu *self) {
  return self->dataSize();
}

//  FunctionCode QModbusPdu::functionCode() const
extern "C" Q_DECL_EXPORT
QModbusPdu::FunctionCode ritual_ZNK10QModbusPdu12functionCodeEv(
    const QModbusPdu *self) {
  return self->functionCode();
}

//  void QModbusPdu::setFunctionCode(FunctionCode code)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QModbusPdu15setFunctionCodeENS_12FunctionCodeE(
    QModbusPdu *self,
    QModbusPdu::FunctionCode code) {
  self->setFunctionCode(code);
}

//  QByteArray QModbusPdu::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK10QModbusPdu4dataEv(const QModbusPdu *self) {
  return new QByteArray(self->data());
}

//  void QModbusPdu::setData(const QByteArray &newData)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QModbusPdu7setDataERK10QByteArray(
    QModbusPdu *self,
    const QByteArray *newData) {
  self->setData(*newData);
}

//  QModbusPdu::QModbusPdu(FunctionCode code, const QByteArray &newData)
extern "C" Q_DECL_EXPORT
QModbusPdu *ritual_ZN10QModbusPduC1ENS_12FunctionCodeERK10QByteArray(
    QModbusPdu::FunctionCode code,
    const QByteArray *newData) {
  return new CuteQModbusPdu(code, *newData);
}

//  QModbusPdu::QModbusPdu(const QModbusPdu &a0)
extern "C" Q_DECL_EXPORT
QModbusPdu *ritual_ZN10QModbusPduC1ERKS_(const QModbusPdu *a0) {
  return new CuteQModbusPdu(*a0);
}

//  QModbusPdu &QModbusPdu::operator=(const QModbusPdu &a0)
extern "C" Q_DECL_EXPORT
QModbusPdu *ritual_ZN10QModbusPduaSERKS_(
    QModbusPdu *self,
    const QModbusPdu *a0) {
  return &(self->operator=(*a0));
}

//  a Python function taken by a CuteQModbusPdu, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QModbusPdu(QModbusPdu *self, const char *key, void *call) {
  return static_cast<CuteQModbusPdu *>(self)->take(key, call);
}

//  void QModbusPdu::setFunctionCode(FunctionCode code)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QModbusPdu15setFunctionCodeENS_12FunctionCodeE(
    QModbusPdu *self,
    QModbusPdu::FunctionCode code) {
  self->QModbusPdu::setFunctionCode(code);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member FunctionCode QModbusPdu::m_code
extern "C" Q_DECL_EXPORT
QModbusPdu::FunctionCode ritual_get_10QModbusPdu6m_code(QModbusPdu *self) {
  return self->m_code;
}

//  writes the data member FunctionCode QModbusPdu::m_code
extern "C" Q_DECL_EXPORT
void ritual_set_10QModbusPdu6m_code(
    QModbusPdu *self,
    QModbusPdu::FunctionCode value) {
  self->m_code = value;
}

//  reads the data member QByteArray QModbusPdu::m_data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10QModbusPdu6m_data(QModbusPdu *self) {
  return &self->m_data;
}

//  writes the data member QByteArray QModbusPdu::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_10QModbusPdu6m_data(
    QModbusPdu *self,
    const QByteArray *value) {
  self->m_data = *value;
}

//  Written by hand on 2026-12-06: Qt's templates of QModbusPdu that take
//  one number or one list, for each type Qt's own 'static_assert' lets
//  through: quint8 and quint16. Each ritual calls the template as Qt's own
//  'encode(Args ... newData)' and 'decode(Args ... newData)' call it, with
//  a stream and one argument, so the compiler picks the same template.
//  The templates taking any number of arguments have no ritual: C++ fixes
//  their count when it compiles, so the cute functions 'encode' and
//  'decode' do their few lines in Python and call these once for each
//  argument.

//  void QModbusPdu::encode<quint8>(QDataStream *stream, const quint8 &t)
extern "C" Q_DECL_EXPORT
void ritual_cute_modbus_pdu_encode_quint8(
    QModbusPdu *self,
    QDataStream *stream,
    quint8 t) {
  self->encode(stream, t);
}

//  void QModbusPdu::encode<quint16>(QDataStream *stream, const quint16 &t)
extern "C" Q_DECL_EXPORT
void ritual_cute_modbus_pdu_encode_quint16(
    QModbusPdu *self,
    QDataStream *stream,
    quint16 t) {
  self->encode(stream, t);
}

//  void QModbusPdu::encode<quint8>(QDataStream *stream,
//      const QList<quint8> &vector)
extern "C" Q_DECL_EXPORT
void ritual_cute_modbus_pdu_encode_list_quint8(
    QModbusPdu *self,
    QDataStream *stream,
    const QList<quint8> *vector) {
  self->encode(stream, *vector);
}

//  void QModbusPdu::encode<quint16>(QDataStream *stream,
//      const QList<quint16> &vector)
extern "C" Q_DECL_EXPORT
void ritual_cute_modbus_pdu_encode_list_quint16(
    QModbusPdu *self,
    QDataStream *stream,
    const QList<quint16> *vector) {
  self->encode(stream, *vector);
}

//  void QModbusPdu::decode<quint8 *>(QDataStream *stream, quint8 *&t)
//      const: Qt's template takes the address of the number it reads into.
extern "C" Q_DECL_EXPORT
void ritual_cute_modbus_pdu_decode_quint8(
    const QModbusPdu *self,
    QDataStream *stream,
    quint8 *t) {
  self->decode(stream, t);
}

//  void QModbusPdu::decode<quint16 *>(QDataStream *stream, quint16 *&t)
//      const: Qt's template takes the address of the number it reads into.
extern "C" Q_DECL_EXPORT
void ritual_cute_modbus_pdu_decode_quint16(
    const QModbusPdu *self,
    QDataStream *stream,
    quint16 *t) {
  self->decode(stream, t);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QModbusPdu, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusPdu() {
  return new QMetaType(QMetaType::fromType<QModbusPdu>());
}
