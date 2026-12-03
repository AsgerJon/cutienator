//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/qsqldriver.h, Qt 6.12.0. Changes made here are lost.
#include <QtSql/qsqldriver.h>
#include <QtCore/qstring.h>
#include <QtSql/qsqlindex.h>
#include <QtSql/qsqlrecord.h>
#include <QtSql/qsqlfield.h>
#include <QtSql/qsqlerror.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QSqlDriver may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSqlDriver : QSqlDriver {
  using QSqlDriver::setOpen;
  using QSqlDriver::setOpenError;
  using QSqlDriver::setLastError;
};

//  A QSqlDriver that Python can take functions over in. Every QSqlDriver
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSqlDriverCall0)(const void *, int *);
typedef bool (*CuteQSqlDriverCall1)(const void *, int *);
typedef bool (*CuteQSqlDriverCall2)(const void *, int *);
typedef bool (*CuteQSqlDriverCall3)(const void *, int *);
typedef const QList<QString> * (*CuteQSqlDriverCall4)(const void *, int, int *);
typedef const QSqlIndex * (*CuteQSqlDriverCall5)(const void *, const QString *, int *);
typedef const QSqlRecord * (*CuteQSqlDriverCall6)(const void *, const QString *, int *);
typedef QString * (*CuteQSqlDriverCall7)(const void *, const QSqlField *, bool, int *);
typedef QString * (*CuteQSqlDriverCall8)(const void *, const QString *, int, int *);
typedef QString * (*CuteQSqlDriverCall9)(const void *, int, const QString *, const QSqlRecord *, bool, int *);
typedef const QVariant * (*CuteQSqlDriverCall10)(const void *, int *);
typedef bool (*CuteQSqlDriverCall11)(const void *, int, int *);
typedef void (*CuteQSqlDriverCall12)(const void *, int *);
typedef void * (*CuteQSqlDriverCall13)(const void *, int *);
typedef bool (*CuteQSqlDriverCall14)(const void *, const QString *, const QString *, const QString *, const QString *, int, const QString *, int *);
typedef bool (*CuteQSqlDriverCall15)(const void *, const QString *, int *);
typedef bool (*CuteQSqlDriverCall16)(const void *, const QString *, int *);
typedef const QList<QString> * (*CuteQSqlDriverCall17)(const void *, int *);
typedef bool (*CuteQSqlDriverCall18)(const void *, const QString *, int, int *);
typedef QString * (*CuteQSqlDriverCall19)(const void *, const QString *, int, int *);
typedef int (*CuteQSqlDriverCall20)(const void *, int, int *);
typedef bool (*CuteQSqlDriverCall21)(const void *, int *);
typedef void (*CuteQSqlDriverCall22)(const void *, bool, int *);
typedef void (*CuteQSqlDriverCall23)(const void *, bool, int *);
typedef void (*CuteQSqlDriverCall24)(const void *, const QSqlError *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSqlDriverCall25)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSqlDriverCall26)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlDriverCall27)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlDriverCall28)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlDriverCall29)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlDriverCall30)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlDriverCall31)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSqlDriver : public QSqlDriver {
public:
  using QSqlDriver::QSqlDriver;
  void *taken[32] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK10QSqlDriver6isOpenEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver16beginTransactionEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver17commitTransactionEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver19rollbackTransactionEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver6tablesEN4QSql9TableTypeE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver12primaryIndexERK7QString")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver6recordERK7QString")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver11formatValueERK9QSqlFieldb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver16escapeIdentifierERK7QStringNS_14IdentifierTypeE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver12sqlStatementENS_13StatementTypeERK7QStringRK10QSqlRecordb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver6handleEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver10hasFeatureENS_13DriverFeatureE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver5closeEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver12createResultEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver4openERK7QStringS2_S2_S2_iS2_")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver23subscribeToNotificationERK7QString")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver27unsubscribeFromNotificationERK7QString")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver25subscribedToNotificationsEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver19isIdentifierEscapedERK7QStringNS_14IdentifierTypeE")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver15stripDelimitersERK7QStringNS_14IdentifierTypeE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QSqlDriver23maximumIdentifierLengthENS_14IdentifierTypeE")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver11cancelQueryEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver7setOpenEb")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver12setOpenErrorEb")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QSqlDriver12setLastErrorERK9QSqlError")) {
      taken[24] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QSqlDriver::isOpen() const
  bool isOpen() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall0 cuteCall = reinterpret_cast<CuteQSqlDriverCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::isOpen();
  }

  //  bool QSqlDriver::beginTransaction()
  bool beginTransaction() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall1 cuteCall = reinterpret_cast<CuteQSqlDriverCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::beginTransaction();
  }

  //  bool QSqlDriver::commitTransaction()
  bool commitTransaction() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall2 cuteCall = reinterpret_cast<CuteQSqlDriverCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::commitTransaction();
  }

  //  bool QSqlDriver::rollbackTransaction()
  bool rollbackTransaction() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall3 cuteCall = reinterpret_cast<CuteQSqlDriverCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::rollbackTransaction();
  }

  //  QStringList QSqlDriver::tables(QSql::TableType tableType) const
  QStringList tables(QSql::TableType tableType) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall4 cuteCall = reinterpret_cast<CuteQSqlDriverCall4>(taken[4]);
      const QList<QString> * cuteGiven = cuteCall(this, static_cast<int>(tableType), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlDriver::tables(tableType);
  }

  //  QSqlIndex QSqlDriver::primaryIndex(const QString &tableName) const
  QSqlIndex primaryIndex(const QString &tableName) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall5 cuteCall = reinterpret_cast<CuteQSqlDriverCall5>(taken[5]);
      const QSqlIndex * cuteGiven = cuteCall(this, &tableName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlDriver::primaryIndex(tableName);
  }

  //  QSqlRecord QSqlDriver::record(const QString &tableName) const
  QSqlRecord record(const QString &tableName) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall6 cuteCall = reinterpret_cast<CuteQSqlDriverCall6>(taken[6]);
      const QSqlRecord * cuteGiven = cuteCall(this, &tableName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlDriver::record(tableName);
  }

  //  QString QSqlDriver::formatValue(const QSqlField &field, bool
  //      trimStrings) const
  QString formatValue(
      const QSqlField &field,
      bool trimStrings) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall7 cuteCall = reinterpret_cast<CuteQSqlDriverCall7>(taken[7]);
      QString * cuteGiven = cuteCall(this, &field, trimStrings, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QSqlDriver::formatValue(field, trimStrings);
  }

  //  QString QSqlDriver::escapeIdentifier(const QString &identifier,
  //      IdentifierType type) const
  QString escapeIdentifier(
      const QString &identifier,
      QSqlDriver::IdentifierType type) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall8 cuteCall = reinterpret_cast<CuteQSqlDriverCall8>(taken[8]);
      QString * cuteGiven = cuteCall(this, &identifier, static_cast<int>(type), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QSqlDriver::escapeIdentifier(identifier, type);
  }

  //  QString QSqlDriver::sqlStatement(StatementType type, const QString
  //      &tableName, const QSqlRecord &rec, bool preparedStatement) const
  QString sqlStatement(
      QSqlDriver::StatementType type,
      const QString &tableName,
      const QSqlRecord &rec,
      bool preparedStatement) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall9 cuteCall = reinterpret_cast<CuteQSqlDriverCall9>(taken[9]);
      QString * cuteGiven = cuteCall(this, static_cast<int>(type), &tableName, &rec, preparedStatement, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QSqlDriver::sqlStatement(type, tableName, rec, preparedStatement);
  }

  //  QVariant QSqlDriver::handle() const
  QVariant handle() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall10 cuteCall = reinterpret_cast<CuteQSqlDriverCall10>(taken[10]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlDriver::handle();
  }

  //  bool QSqlDriver::hasFeature(DriverFeature f) const
  bool hasFeature(QSqlDriver::DriverFeature f) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall11 cuteCall = reinterpret_cast<CuteQSqlDriverCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, static_cast<int>(f), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSqlDriver::close()
  void close() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall12 cuteCall = reinterpret_cast<CuteQSqlDriverCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QSqlResult *QSqlDriver::createResult() const
  QSqlResult *createResult() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall13 cuteCall = reinterpret_cast<CuteQSqlDriverCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSqlResult *>(cuteGiven);
    }
    return nullptr;
  }

  //  bool QSqlDriver::open(const QString &db, const QString &user, const
  //      QString &password, const QString &host, int port, const QString
  //      &connOpts)
  bool open(
      const QString &db,
      const QString &user,
      const QString &password,
      const QString &host,
      int port,
      const QString &connOpts) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall14 cuteCall = reinterpret_cast<CuteQSqlDriverCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &db, &user, &password, &host, port, &connOpts, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QSqlDriver::subscribeToNotification(const QString &name)
  bool subscribeToNotification(const QString &name) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall15 cuteCall = reinterpret_cast<CuteQSqlDriverCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::subscribeToNotification(name);
  }

  //  bool QSqlDriver::unsubscribeFromNotification(const QString &name)
  bool unsubscribeFromNotification(const QString &name) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall16 cuteCall = reinterpret_cast<CuteQSqlDriverCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::unsubscribeFromNotification(name);
  }

  //  QStringList QSqlDriver::subscribedToNotifications() const
  QStringList subscribedToNotifications() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall17 cuteCall = reinterpret_cast<CuteQSqlDriverCall17>(taken[17]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlDriver::subscribedToNotifications();
  }

  //  bool QSqlDriver::isIdentifierEscaped(const QString &identifier,
  //      IdentifierType type) const
  bool isIdentifierEscaped(
      const QString &identifier,
      QSqlDriver::IdentifierType type) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall18 cuteCall = reinterpret_cast<CuteQSqlDriverCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, &identifier, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::isIdentifierEscaped(identifier, type);
  }

  //  QString QSqlDriver::stripDelimiters(const QString &identifier,
  //      IdentifierType type) const
  QString stripDelimiters(
      const QString &identifier,
      QSqlDriver::IdentifierType type) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall19 cuteCall = reinterpret_cast<CuteQSqlDriverCall19>(taken[19]);
      QString * cuteGiven = cuteCall(this, &identifier, static_cast<int>(type), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QSqlDriver::stripDelimiters(identifier, type);
  }

  //  int QSqlDriver::maximumIdentifierLength(IdentifierType type) const
  int maximumIdentifierLength(
      QSqlDriver::IdentifierType type) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall20 cuteCall = reinterpret_cast<CuteQSqlDriverCall20>(taken[20]);
      int cuteGiven = cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::maximumIdentifierLength(type);
  }

  //  bool QSqlDriver::cancelQuery()
  bool cancelQuery() override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall21 cuteCall = reinterpret_cast<CuteQSqlDriverCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlDriver::cancelQuery();
  }

  //  void QSqlDriver::setOpen(bool o)
  void setOpen(bool o) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall22 cuteCall = reinterpret_cast<CuteQSqlDriverCall22>(taken[22]);
      cuteCall(this, o, &cuteHandled);
      if (cuteHandled) return;
    }
    QSqlDriver::setOpen(o);
  }

  //  void QSqlDriver::setOpenError(bool e)
  void setOpenError(bool e) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall23 cuteCall = reinterpret_cast<CuteQSqlDriverCall23>(taken[23]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QSqlDriver::setOpenError(e);
  }

  //  void QSqlDriver::setLastError(const QSqlError &e)
  void setLastError(const QSqlError &e) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall24 cuteCall = reinterpret_cast<CuteQSqlDriverCall24>(taken[24]);
      cuteCall(this, &e, &cuteHandled);
      if (cuteHandled) return;
    }
    QSqlDriver::setLastError(e);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall25 cuteCall = reinterpret_cast<CuteQSqlDriverCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall26 cuteCall = reinterpret_cast<CuteQSqlDriverCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall27 cuteCall = reinterpret_cast<CuteQSqlDriverCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall28 cuteCall = reinterpret_cast<CuteQSqlDriverCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall29 cuteCall = reinterpret_cast<CuteQSqlDriverCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall30 cuteCall = reinterpret_cast<CuteQSqlDriverCall30>(taken[30]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQSqlDriverCall31 cuteCall = reinterpret_cast<CuteQSqlDriverCall31>(taken[31]);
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
    return cuteClassMeta ? cuteClassMeta : QSqlDriver::metaObject();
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
    return QSqlDriver::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSqlDriver::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QSqlDriver10metaObjectEv(
    const QSqlDriver *self) {
  return self->metaObject();
}

//  void *QSqlDriver::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QSqlDriver11qt_metacastEPKc(
    QSqlDriver *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSqlDriver::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QSqlDriver11qt_metacallEN11QMetaObject4CallEiPPv(
    QSqlDriver *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSqlDriver::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QSqlDriver2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSqlDriver::tr(s, c, n));
}

//  QSqlDriverPrivate *QSqlDriver::d_func()
extern "C" Q_DECL_EXPORT
QSqlDriverPrivate *ritual_ZN10QSqlDriver6d_funcEv(QSqlDriver *self) {
  return self->d_func();
}

//  const QSqlDriverPrivate *QSqlDriver::d_func() const
extern "C" Q_DECL_EXPORT
const QSqlDriverPrivate *ritual_ZNK10QSqlDriver6d_funcEv(
    const QSqlDriver *self) {
  return self->d_func();
}

//  QSqlDriver::QSqlDriver(QObject *parent)
extern "C" Q_DECL_EXPORT
QSqlDriver *ritual_ZN10QSqlDriverC1EP7QObject(QObject *parent) {
  return new CuteQSqlDriver(parent);
}

//  QSqlDriver::~QSqlDriver()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSqlDriverD1Ev(QSqlDriver *self) {
  delete self;
}

//  bool QSqlDriver::isOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QSqlDriver6isOpenEv(const QSqlDriver *self) {
  return self->isOpen();
}

//  bool QSqlDriver::isOpenError() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QSqlDriver11isOpenErrorEv(const QSqlDriver *self) {
  return self->isOpenError();
}

//  bool QSqlDriver::beginTransaction()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSqlDriver16beginTransactionEv(QSqlDriver *self) {
  return self->beginTransaction();
}

//  bool QSqlDriver::commitTransaction()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSqlDriver17commitTransactionEv(QSqlDriver *self) {
  return self->commitTransaction();
}

//  bool QSqlDriver::rollbackTransaction()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSqlDriver19rollbackTransactionEv(QSqlDriver *self) {
  return self->rollbackTransaction();
}

//  QStringList QSqlDriver::tables(QSql::TableType tableType) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10QSqlDriver6tablesEN4QSql9TableTypeE(
    const QSqlDriver *self,
    QSql::TableType tableType) {
  return new QList<QString>(self->tables(tableType));
}

//  QSqlIndex QSqlDriver::primaryIndex(const QString &tableName) const
extern "C" Q_DECL_EXPORT
QSqlIndex *ritual_ZNK10QSqlDriver12primaryIndexERK7QString(
    const QSqlDriver *self,
    const QString *tableName) {
  return new QSqlIndex(self->primaryIndex(*tableName));
}

//  QSqlRecord QSqlDriver::record(const QString &tableName) const
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_ZNK10QSqlDriver6recordERK7QString(
    const QSqlDriver *self,
    const QString *tableName) {
  return new QSqlRecord(self->record(*tableName));
}

//  QString QSqlDriver::formatValue(const QSqlField &field, bool trimStrings)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QSqlDriver11formatValueERK9QSqlFieldb(
    const QSqlDriver *self,
    const QSqlField *field,
    bool trimStrings) {
  return new QString(self->formatValue(*field, trimStrings));
}

//  QString QSqlDriver::escapeIdentifier(const QString &identifier,
//      IdentifierType type) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QSqlDriver16escapeIdentifierERK7QStringNS_14IdentifierTypeE(
    const QSqlDriver *self,
    const QString *identifier,
    QSqlDriver::IdentifierType type) {
  return new QString(self->escapeIdentifier(*identifier, type));
}

//  QString QSqlDriver::sqlStatement(StatementType type, const QString
//      &tableName, const QSqlRecord &rec, bool preparedStatement) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QSqlDriver12sqlStatementENS_13StatementTypeERK7QStringRK10QSqlRecordb(
    const QSqlDriver *self,
    QSqlDriver::StatementType type,
    const QString *tableName,
    const QSqlRecord *rec,
    bool preparedStatement) {
  return new QString(
      self->sqlStatement(
          type,
          *tableName,
          *rec,
          preparedStatement));
}

//  QSqlError QSqlDriver::lastError() const
extern "C" Q_DECL_EXPORT
QSqlError *ritual_ZNK10QSqlDriver9lastErrorEv(const QSqlDriver *self) {
  return new QSqlError(self->lastError());
}

//  QVariant QSqlDriver::handle() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10QSqlDriver6handleEv(const QSqlDriver *self) {
  return new QVariant(self->handle());
}

//  bool QSqlDriver::hasFeature(DriverFeature f) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QSqlDriver10hasFeatureENS_13DriverFeatureE(
    const QSqlDriver *self,
    QSqlDriver::DriverFeature f) {
  return self->hasFeature(f);
}

//  void QSqlDriver::close()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSqlDriver5closeEv(QSqlDriver *self) {
  self->close();
}

//  QSqlResult *QSqlDriver::createResult() const
extern "C" Q_DECL_EXPORT
QSqlResult *ritual_ZNK10QSqlDriver12createResultEv(const QSqlDriver *self) {
  return self->createResult();
}

//  bool QSqlDriver::open(const QString &db, const QString &user, const
//      QString &password, const QString &host, int port, const QString
//      &connOpts)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSqlDriver4openERK7QStringS2_S2_S2_iS2_(
    QSqlDriver *self,
    const QString *db,
    const QString *user,
    const QString *password,
    const QString *host,
    int port,
    const QString *connOpts) {
  return self->open(*db, *user, *password, *host, port, *connOpts);
}

//  bool QSqlDriver::subscribeToNotification(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSqlDriver23subscribeToNotificationERK7QString(
    QSqlDriver *self,
    const QString *name) {
  return self->subscribeToNotification(*name);
}

//  bool QSqlDriver::unsubscribeFromNotification(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSqlDriver27unsubscribeFromNotificationERK7QString(
    QSqlDriver *self,
    const QString *name) {
  return self->unsubscribeFromNotification(*name);
}

//  QStringList QSqlDriver::subscribedToNotifications() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10QSqlDriver25subscribedToNotificationsEv(
    const QSqlDriver *self) {
  return new QList<QString>(self->subscribedToNotifications());
}

//  bool QSqlDriver::isIdentifierEscaped(const QString &identifier,
//      IdentifierType type) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QSqlDriver19isIdentifierEscapedERK7QStringNS_14IdentifierTypeE(
    const QSqlDriver *self,
    const QString *identifier,
    QSqlDriver::IdentifierType type) {
  return self->isIdentifierEscaped(*identifier, type);
}

//  QString QSqlDriver::stripDelimiters(const QString &identifier,
//      IdentifierType type) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QSqlDriver15stripDelimitersERK7QStringNS_14IdentifierTypeE(
    const QSqlDriver *self,
    const QString *identifier,
    QSqlDriver::IdentifierType type) {
  return new QString(self->stripDelimiters(*identifier, type));
}

//  void
//      QSqlDriver::setNumericalPrecisionPolicy(QSql::NumericalPrecisionPolic
//      y precisionPolicy)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSqlDriver27setNumericalPrecisionPolicyEN4QSql24NumericalPrecisionPolicyE(
    QSqlDriver *self,
    QSql::NumericalPrecisionPolicy precisionPolicy) {
  self->setNumericalPrecisionPolicy(precisionPolicy);
}

//  QSql::NumericalPrecisionPolicy QSqlDriver::numericalPrecisionPolicy()
//      const
extern "C" Q_DECL_EXPORT
QSql::NumericalPrecisionPolicy ritual_ZNK10QSqlDriver24numericalPrecisionPolicyEv(
    const QSqlDriver *self) {
  return self->numericalPrecisionPolicy();
}

//  DbmsType QSqlDriver::dbmsType() const
extern "C" Q_DECL_EXPORT
QSqlDriver::DbmsType ritual_ZNK10QSqlDriver8dbmsTypeEv(
    const QSqlDriver *self) {
  return self->dbmsType();
}

//  int QSqlDriver::maximumIdentifierLength(IdentifierType type) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QSqlDriver23maximumIdentifierLengthENS_14IdentifierTypeE(
    const QSqlDriver *self,
    QSqlDriver::IdentifierType type) {
  return self->maximumIdentifierLength(type);
}

//  QString QSqlDriver::connectionName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QSqlDriver14connectionNameEv(const QSqlDriver *self) {
  return new QString(self->connectionName());
}

//  bool QSqlDriver::cancelQuery()
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QSqlDriver11cancelQueryEv(QSqlDriver *self) {
  return self->cancelQuery();
}

//  void QSqlDriver::notification(const QString &name,
//      QSqlDriver::NotificationSource source, const QVariant &payload)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSqlDriver12notificationERK7QStringNS_18NotificationSourceERK8QVariant(
    QSqlDriver *self,
    const QString *name,
    QSqlDriver::NotificationSource source,
    const QVariant *payload) {
  self->notification(*name, source, *payload);
}

//  QSqlDriver::QSqlDriver(QSqlDriverPrivate &dd, QObject *parent)
extern "C" Q_DECL_EXPORT
QSqlDriver *ritual_ZN10QSqlDriverC1ER17QSqlDriverPrivateP7QObject(
    QSqlDriverPrivate *dd,
    QObject *parent) {
  return new CuteQSqlDriver(*dd, parent);
}

//  void QSqlDriver::setOpen(bool o)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSqlDriver7setOpenEb(QSqlDriver *self, bool o) {
  self->setOpen(o);
}

//  void QSqlDriver::setOpenError(bool e)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSqlDriver12setOpenErrorEb(QSqlDriver *self, bool e) {
  self->setOpenError(e);
}

//  void QSqlDriver::setLastError(const QSqlError &e)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QSqlDriver12setLastErrorERK9QSqlError(
    QSqlDriver *self,
    const QSqlError *e) {
  self->setLastError(*e);
}

//  a Python function taken by a CuteQSqlDriver, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSqlDriver(QSqlDriver *self, const char *key, void *call) {
  return static_cast<CuteQSqlDriver *>(self)->take(key, call);
}

//  the method list moc wrote for QSqlDriver, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSqlDriver() {
  return &QSqlDriver::staticMetaObject;
}

//  bool QSqlDriver::isOpen() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QSqlDriver6isOpenEv(const QSqlDriver *self) {
  return self->QSqlDriver::isOpen();
}

//  bool QSqlDriver::beginTransaction()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSqlDriver16beginTransactionEv(QSqlDriver *self) {
  return self->QSqlDriver::beginTransaction();
}

//  bool QSqlDriver::commitTransaction()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSqlDriver17commitTransactionEv(QSqlDriver *self) {
  return self->QSqlDriver::commitTransaction();
}

//  bool QSqlDriver::rollbackTransaction()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSqlDriver19rollbackTransactionEv(QSqlDriver *self) {
  return self->QSqlDriver::rollbackTransaction();
}

//  QSqlIndex QSqlDriver::primaryIndex(const QString &tableName) const
extern "C" Q_DECL_EXPORT
QSqlIndex *ritual_own_ZNK10QSqlDriver12primaryIndexERK7QString(
    const QSqlDriver *self,
    const QString *tableName) {
  return new QSqlIndex(self->QSqlDriver::primaryIndex(*tableName));
}

//  QSqlRecord QSqlDriver::record(const QString &tableName) const
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_own_ZNK10QSqlDriver6recordERK7QString(
    const QSqlDriver *self,
    const QString *tableName) {
  return new QSqlRecord(self->QSqlDriver::record(*tableName));
}

//  QString QSqlDriver::formatValue(const QSqlField &field, bool trimStrings)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK10QSqlDriver11formatValueERK9QSqlFieldb(
    const QSqlDriver *self,
    const QSqlField *field,
    bool trimStrings) {
  return new QString(self->QSqlDriver::formatValue(*field, trimStrings));
}

//  QString QSqlDriver::escapeIdentifier(const QString &identifier,
//      IdentifierType type) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK10QSqlDriver16escapeIdentifierERK7QStringNS_14IdentifierTypeE(
    const QSqlDriver *self,
    const QString *identifier,
    QSqlDriver::IdentifierType type) {
  return new QString(self->QSqlDriver::escapeIdentifier(*identifier, type));
}

//  QString QSqlDriver::sqlStatement(StatementType type, const QString
//      &tableName, const QSqlRecord &rec, bool preparedStatement) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK10QSqlDriver12sqlStatementENS_13StatementTypeERK7QStringRK10QSqlRecordb(
    const QSqlDriver *self,
    QSqlDriver::StatementType type,
    const QString *tableName,
    const QSqlRecord *rec,
    bool preparedStatement) {
  return new QString(
      self->QSqlDriver::sqlStatement(
          type,
          *tableName,
          *rec,
          preparedStatement));
}

//  QVariant QSqlDriver::handle() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK10QSqlDriver6handleEv(const QSqlDriver *self) {
  return new QVariant(self->QSqlDriver::handle());
}

//  bool QSqlDriver::subscribeToNotification(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSqlDriver23subscribeToNotificationERK7QString(
    QSqlDriver *self,
    const QString *name) {
  return self->QSqlDriver::subscribeToNotification(*name);
}

//  bool QSqlDriver::unsubscribeFromNotification(const QString &name)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSqlDriver27unsubscribeFromNotificationERK7QString(
    QSqlDriver *self,
    const QString *name) {
  return self->QSqlDriver::unsubscribeFromNotification(*name);
}

//  bool QSqlDriver::isIdentifierEscaped(const QString &identifier,
//      IdentifierType type) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QSqlDriver19isIdentifierEscapedERK7QStringNS_14IdentifierTypeE(
    const QSqlDriver *self,
    const QString *identifier,
    QSqlDriver::IdentifierType type) {
  return self->QSqlDriver::isIdentifierEscaped(*identifier, type);
}

//  QString QSqlDriver::stripDelimiters(const QString &identifier,
//      IdentifierType type) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK10QSqlDriver15stripDelimitersERK7QStringNS_14IdentifierTypeE(
    const QSqlDriver *self,
    const QString *identifier,
    QSqlDriver::IdentifierType type) {
  return new QString(self->QSqlDriver::stripDelimiters(*identifier, type));
}

//  int QSqlDriver::maximumIdentifierLength(IdentifierType type) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QSqlDriver23maximumIdentifierLengthENS_14IdentifierTypeE(
    const QSqlDriver *self,
    QSqlDriver::IdentifierType type) {
  return self->QSqlDriver::maximumIdentifierLength(type);
}

//  bool QSqlDriver::cancelQuery()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QSqlDriver11cancelQueryEv(QSqlDriver *self) {
  return self->QSqlDriver::cancelQuery();
}

//  void QSqlDriver::setOpen(bool o)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSqlDriver7setOpenEb(QSqlDriver *self, bool o) {
  static_cast<OwnQSqlDriver *>(self)->OwnQSqlDriver::setOpen(o);
}

//  void QSqlDriver::setOpenError(bool e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSqlDriver12setOpenErrorEb(QSqlDriver *self, bool e) {
  static_cast<OwnQSqlDriver *>(self)->OwnQSqlDriver::setOpenError(e);
}

//  void QSqlDriver::setLastError(const QSqlError &e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QSqlDriver12setLastErrorERK9QSqlError(
    QSqlDriver *self,
    const QSqlError *e) {
  static_cast<OwnQSqlDriver *>(self)->OwnQSqlDriver::setLastError(*e);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QStringList QSqlDriver::tables(QSql::TableType tableType) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK10QSqlDriver6tablesEN4QSql9TableTypeE(
    const QSqlDriver *self,
    QSql::TableType tableType) {
  return new QList<QString>(self->QSqlDriver::tables(tableType));
}

//  QStringList QSqlDriver::subscribedToNotifications() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK10QSqlDriver25subscribedToNotificationsEv(
    const QSqlDriver *self) {
  return new QList<QString>(self->QSqlDriver::subscribedToNotifications());
}
