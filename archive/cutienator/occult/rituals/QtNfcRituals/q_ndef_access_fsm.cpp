//  Written by dev_tooling.RitualGenerator from the records of
//  QtNfc/6.12.0/QtNfc/private/qndefaccessfsm_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: completed by hand: getCommand and getMessage (virtual,
//  called through the object). Kept as it is when the generator runs again.
#include <QtNfc/private/qtnfcglobal_p.h>
#include <QtNfc/QtNfc>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNfc/private/qndefaccessfsm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtNfc/qndefmessage.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QNdefAccessFsm that Python can take functions over in. Every QNdefAccessFsm
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QByteArray * (*CuteQNdefAccessFsmCall0)(const void *, QNdefAccessFsm::Action *, int *);
typedef int (*CuteQNdefAccessFsmCall1)(const void *, const QByteArray *, int *);
typedef const QNdefMessage * (*CuteQNdefAccessFsmCall2)(const void *, QNdefAccessFsm::Action *, int *);
typedef int (*CuteQNdefAccessFsmCall3)(const void *, int *);
typedef int (*CuteQNdefAccessFsmCall4)(const void *, int *);
typedef int (*CuteQNdefAccessFsmCall5)(const void *, const QList<QNdefMessage> *, int *);
class CuteQNdefAccessFsm : public QNdefAccessFsm {
public:
  using QNdefAccessFsm::QNdefAccessFsm;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QNdefAccessFsm10getCommandERNS_6ActionE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QNdefAccessFsm15provideResponseERK10QByteArray")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QNdefAccessFsm10getMessageERNS_6ActionE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QNdefAccessFsm17detectNdefSupportEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QNdefAccessFsm12readMessagesEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QNdefAccessFsm13writeMessagesERK5QListI12QNdefMessageE")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  QByteArray QNdefAccessFsm::getCommand(Action &nextAction)
  QByteArray getCommand(QNdefAccessFsm::Action &nextAction) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNdefAccessFsmCall0 cuteCall = reinterpret_cast<CuteQNdefAccessFsmCall0>(taken[0]);
      const QByteArray * cuteGiven = cuteCall(this, &nextAction, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QByteArray();
  }

  //  Action QNdefAccessFsm::provideResponse(const QByteArray &response)
  QNdefAccessFsm::Action provideResponse(
      const QByteArray &response) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNdefAccessFsmCall1 cuteCall = reinterpret_cast<CuteQNdefAccessFsmCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &response, &cuteHandled);
      if (cuteHandled) return static_cast<QNdefAccessFsm::Action>(cuteGiven);
    }
    return QNdefAccessFsm::Action();
  }

  //  QNdefMessage QNdefAccessFsm::getMessage(Action &nextAction)
  QNdefMessage getMessage(QNdefAccessFsm::Action &nextAction) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQNdefAccessFsmCall2 cuteCall = reinterpret_cast<CuteQNdefAccessFsmCall2>(taken[2]);
      const QNdefMessage * cuteGiven = cuteCall(this, &nextAction, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QNdefMessage();
  }

  //  Action QNdefAccessFsm::detectNdefSupport()
  QNdefAccessFsm::Action detectNdefSupport() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQNdefAccessFsmCall3 cuteCall = reinterpret_cast<CuteQNdefAccessFsmCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QNdefAccessFsm::Action>(cuteGiven);
    }
    return QNdefAccessFsm::Action();
  }

  //  Action QNdefAccessFsm::readMessages()
  QNdefAccessFsm::Action readMessages() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQNdefAccessFsmCall4 cuteCall = reinterpret_cast<CuteQNdefAccessFsmCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QNdefAccessFsm::Action>(cuteGiven);
    }
    return QNdefAccessFsm::Action();
  }

  //  Action QNdefAccessFsm::writeMessages(const QList<QNdefMessage>
  //      &messages)
  QNdefAccessFsm::Action writeMessages(
      const QList<QNdefMessage> &messages) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQNdefAccessFsmCall5 cuteCall = reinterpret_cast<CuteQNdefAccessFsmCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &messages, &cuteHandled);
      if (cuteHandled) return static_cast<QNdefAccessFsm::Action>(cuteGiven);
    }
    return QNdefAccessFsm::Action();
  }
};

//  QNdefAccessFsm::~QNdefAccessFsm()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QNdefAccessFsmD1Ev(QNdefAccessFsm *self) {
  delete self;
}

//  Action QNdefAccessFsm::provideResponse(const QByteArray &response)
extern "C" Q_DECL_EXPORT
QNdefAccessFsm::Action ritual_ZN14QNdefAccessFsm15provideResponseERK10QByteArray(
    QNdefAccessFsm *self,
    const QByteArray *response) {
  return self->provideResponse(*response);
}

//  Action QNdefAccessFsm::detectNdefSupport()
extern "C" Q_DECL_EXPORT
QNdefAccessFsm::Action ritual_ZN14QNdefAccessFsm17detectNdefSupportEv(
    QNdefAccessFsm *self) {
  return self->detectNdefSupport();
}

//  Action QNdefAccessFsm::readMessages()
extern "C" Q_DECL_EXPORT
QNdefAccessFsm::Action ritual_ZN14QNdefAccessFsm12readMessagesEv(
    QNdefAccessFsm *self) {
  return self->readMessages();
}

//  Action QNdefAccessFsm::writeMessages(const QList<QNdefMessage> &messages)
extern "C" Q_DECL_EXPORT
QNdefAccessFsm::Action ritual_ZN14QNdefAccessFsm13writeMessagesERK5QListI12QNdefMessageE(
    QNdefAccessFsm *self,
    const QList<QNdefMessage> *messages) {
  return self->writeMessages(*messages);
}

//  a Python function taken by a CuteQNdefAccessFsm, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNdefAccessFsm(
    QNdefAccessFsm *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNdefAccessFsm *>(self)->take(key, call);
}

//  QByteArray QNdefAccessFsm::getCommand(Action &nextAction)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN14QNdefAccessFsm10getCommandERNS_6ActionE(
    QNdefAccessFsm *self,
    QNdefAccessFsm::Action *nextAction) {
  return new QByteArray(self->getCommand(*nextAction));
}

//  QNdefMessage QNdefAccessFsm::getMessage(Action &nextAction)
extern "C" Q_DECL_EXPORT
QNdefMessage *ritual_ZN14QNdefAccessFsm10getMessageERNS_6ActionE(
    QNdefAccessFsm *self,
    QNdefAccessFsm::Action *nextAction) {
  return new QNdefMessage(self->getMessage(*nextAction));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(pcsclite)

//  the QMetaType of QNdefAccessFsm, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNdefAccessFsm() {
  return new QMetaType(QMetaType::fromType<QNdefAccessFsm>());
}

#endif  // QT_CONFIG(pcsclite)
