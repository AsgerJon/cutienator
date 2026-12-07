//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qdownloadhelperservice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qdownloadhelperservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qurl.h>
#include <cstring>

//  A Qt3DCore::QDownloadRequest that Python can take functions over in. Every Qt3DCore::QDownloadRequest
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_QDownloadRequestCall0)(const void *, int *);
typedef void (*CuteQt3DCore_QDownloadRequestCall1)(const void *, int *);
class CuteQt3DCore_QDownloadRequest : public Qt3DCore::QDownloadRequest {
public:
  using Qt3DCore::QDownloadRequest::QDownloadRequest;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore16QDownloadRequest12onDownloadedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore16QDownloadRequest11onCompletedEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DCore::QDownloadRequest::onDownloaded()
  void onDownloaded() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_QDownloadRequestCall0 call = reinterpret_cast<CuteQt3DCore_QDownloadRequestCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QDownloadRequest::onDownloaded();
  }

  //  void Qt3DCore::QDownloadRequest::onCompleted()
  void onCompleted() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_QDownloadRequestCall1 call = reinterpret_cast<CuteQt3DCore_QDownloadRequestCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  Qt3DCore::QDownloadRequest::QDownloadRequest(const QUrl &url)
extern "C" Q_DECL_EXPORT
Qt3DCore::QDownloadRequest *ritual_ZN8Qt3DCore16QDownloadRequestC1ERK4QUrl(
    const QUrl *url) {
  return new CuteQt3DCore_QDownloadRequest(*url);
}

//  Qt3DCore::QDownloadRequest::~QDownloadRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore16QDownloadRequestD1Ev(
    Qt3DCore::QDownloadRequest *self) {
  delete self;
}

//  QUrl Qt3DCore::QDownloadRequest::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK8Qt3DCore16QDownloadRequest3urlEv(
    const Qt3DCore::QDownloadRequest *self) {
  return new QUrl(self->url());
}

//  bool Qt3DCore::QDownloadRequest::succeeded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore16QDownloadRequest9succeededEv(
    const Qt3DCore::QDownloadRequest *self) {
  return self->succeeded();
}

//  bool Qt3DCore::QDownloadRequest::cancelled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8Qt3DCore16QDownloadRequest9cancelledEv(
    const Qt3DCore::QDownloadRequest *self) {
  return self->cancelled();
}

//  void Qt3DCore::QDownloadRequest::onDownloaded()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore16QDownloadRequest12onDownloadedEv(
    Qt3DCore::QDownloadRequest *self) {
  self->onDownloaded();
}

//  void Qt3DCore::QDownloadRequest::onCompleted()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore16QDownloadRequest11onCompletedEv(
    Qt3DCore::QDownloadRequest *self) {
  self->onCompleted();
}

//  a Python function taken by a CuteQt3DCore_QDownloadRequest, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_QDownloadRequest(
    Qt3DCore::QDownloadRequest *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_QDownloadRequest *>(self)->take(key, call);
}

//  void Qt3DCore::QDownloadRequest::onDownloaded()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8Qt3DCore16QDownloadRequest12onDownloadedEv(
    Qt3DCore::QDownloadRequest *self) {
  self->Qt3DCore::QDownloadRequest::onDownloaded();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  reads the data member QUrl Qt3DCore::QDownloadRequest::m_url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_8Qt3DCore16QDownloadRequest5m_url(
    Qt3DCore::QDownloadRequest *self) {
  return &self->m_url;
}

//  writes the data member QUrl Qt3DCore::QDownloadRequest::m_url
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QDownloadRequest5m_url(
    Qt3DCore::QDownloadRequest *self,
    const QUrl *value) {
  self->m_url = *value;
}

//  reads the data member QByteArray Qt3DCore::QDownloadRequest::m_data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8Qt3DCore16QDownloadRequest6m_data(
    Qt3DCore::QDownloadRequest *self) {
  return &self->m_data;
}

//  writes the data member QByteArray Qt3DCore::QDownloadRequest::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QDownloadRequest6m_data(
    Qt3DCore::QDownloadRequest *self,
    const QByteArray *value) {
  self->m_data = *value;
}

//  reads the data member bool Qt3DCore::QDownloadRequest::m_succeeded
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore16QDownloadRequest11m_succeeded(
    Qt3DCore::QDownloadRequest *self) {
  return self->m_succeeded;
}

//  writes the data member bool Qt3DCore::QDownloadRequest::m_succeeded
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QDownloadRequest11m_succeeded(
    Qt3DCore::QDownloadRequest *self,
    bool value) {
  self->m_succeeded = value;
}

//  reads the data member bool Qt3DCore::QDownloadRequest::m_cancelled
extern "C" Q_DECL_EXPORT
bool ritual_get_8Qt3DCore16QDownloadRequest11m_cancelled(
    Qt3DCore::QDownloadRequest *self) {
  return self->m_cancelled;
}

//  writes the data member bool Qt3DCore::QDownloadRequest::m_cancelled
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore16QDownloadRequest11m_cancelled(
    Qt3DCore::QDownloadRequest *self,
    bool value) {
  self->m_cancelled = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QDownloadRequest, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QDownloadRequest() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QDownloadRequest>());
}
