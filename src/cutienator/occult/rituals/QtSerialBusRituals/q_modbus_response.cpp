//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qmodbuspdu.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialBus/qmodbuspdu.h>
#include <QtCore/qbytearray.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QModbusResponse that Python can take functions over in. Every QModbusResponse
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQModbusResponseCall0)(const void *, int, int *);
class CuteQModbusResponse : public QModbusResponse {
public:
  using QModbusResponse::QModbusResponse;
  CuteQModbusResponse(const QModbusResponse & other) : QModbusResponse(other) {}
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
      int cuteHandled = 0;
      CuteQModbusResponseCall0 cuteCall = reinterpret_cast<CuteQModbusResponseCall0>(taken[0]);
      cuteCall(this, static_cast<int>(code), &cuteHandled);
      if (cuteHandled) return;
    }
    QModbusPdu::setFunctionCode(code);
  }
};

//  QModbusResponse::QModbusResponse()
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_ZN15QModbusResponseC1Ev() {
  return new CuteQModbusResponse();
}

//  QModbusResponse::QModbusResponse(const QModbusPdu &pdu)
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_ZN15QModbusResponseC1ERK10QModbusPdu(
    const QModbusPdu *pdu) {
  return new CuteQModbusResponse(*pdu);
}

//  QModbusResponse::QModbusResponse(FunctionCode code, const QByteArray
//      &newData)
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_ZN15QModbusResponseC1EN10QModbusPdu12FunctionCodeERK10QByteArray(
    QModbusPdu::FunctionCode code,
    const QByteArray *newData) {
  return new CuteQModbusResponse(code, *newData);
}

//  QModbusResponse::~QModbusResponse()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusResponseD1Ev(QModbusResponse *self) {
  delete self;
}

//  int QModbusResponse::minimumDataSize(const QModbusResponse &pdu)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QModbusResponse15minimumDataSizeERKS_(
    const QModbusResponse *pdu) {
  return QModbusResponse::minimumDataSize(*pdu);
}

//  int QModbusResponse::calculateDataSize(const QModbusResponse &pdu)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QModbusResponse17calculateDataSizeERKS_(
    const QModbusResponse *pdu) {
  return QModbusResponse::calculateDataSize(*pdu);
}

//  void QModbusResponse::registerDataSizeCalculator(FunctionCode fc,
//      CalcFuncPtr func)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QModbusResponse26registerDataSizeCalculatorEN10QModbusPdu12FunctionCodeEPFiRKS_E(
    QModbusPdu::FunctionCode fc,
    void *func) {
  QModbusResponse::registerDataSizeCalculator(
      fc,
      reinterpret_cast<QModbusResponse::CalcFuncPtr>(func));
}

//  QModbusResponse::QModbusResponse(const QModbusResponse &other)
extern "C" Q_DECL_EXPORT
QModbusResponse *ritual_ZN15QModbusResponseC1ERKS_(
    const QModbusResponse *other) {
  return new CuteQModbusResponse(*other);
}

//  a Python function taken by a CuteQModbusResponse, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QModbusResponse(
    QModbusResponse *self,
    const char *key,
    void *call) {
  return static_cast<CuteQModbusResponse *>(self)->take(key, call);
}

//  the QMetaType of QModbusResponse, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusResponse() {
  return new QMetaType(QMetaType::fromType<QModbusResponse>());
}
