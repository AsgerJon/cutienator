//  Written by hand on 2026-11-25 from
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qoauthurischemereplyhandler_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt builds the class only with its feature 'urischeme_replyhandler',
//  as the CMakeLists.txt of its oauth directory says, so the whole file
//  stands under it. The feature is private to the part, its line is in
//  the private config header, which comes first.
#include <QtNetworkAuth/qoauthglobal.h>
#include <QtNetworkAuth/private/qtnetworkauth-config_p.h>
#if QT_CONFIG(urischeme_replyhandler)
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/qoauthurischemereplyhandler.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qoauthurischemereplyhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "qabstractoauthreplyhandler_p.h" // for lcReplyHandler()
#include "qoauthurischemereplyhandler.h"
#include "qoauthurischemereplyhandler_p.h"
#include <QtGui/qdesktopservices.h>
#include <private/qobject_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qurlquery.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtnetworkauth/src/oauth/qoauthurischemereplyhandler.cpp, line 153, as _ZNK34QOAuthUriSchemeReplyHandlerPrivate19hasValidRedirectUrlEv
inline bool QOAuthUriSchemeReplyHandlerPrivate::hasValidRedirectUrl() const
{
    // RFC 6749 Section 3.1.2
    return redirectUrl.isValid()
           && !redirectUrl.scheme().isEmpty()
           && redirectUrl.fragment().isEmpty();
}
//  -----------------------------------------------------------------------

//  QOAuthUriSchemeReplyHandler *QOAuthUriSchemeReplyHandlerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QOAuthUriSchemeReplyHandler *ritual_ZN34QOAuthUriSchemeReplyHandlerPrivate6q_funcEv(
    QOAuthUriSchemeReplyHandlerPrivate *self) {
  return self->q_func();
}

//  const QOAuthUriSchemeReplyHandler
//      *QOAuthUriSchemeReplyHandlerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOAuthUriSchemeReplyHandler *ritual_ZNK34QOAuthUriSchemeReplyHandlerPrivate6q_funcEv(
    const QOAuthUriSchemeReplyHandlerPrivate *self) {
  return self->q_func();
}

//  bool QOAuthUriSchemeReplyHandlerPrivate::hasValidRedirectUrl() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK34QOAuthUriSchemeReplyHandlerPrivate19hasValidRedirectUrlEv(
    const QOAuthUriSchemeReplyHandlerPrivate *self) {
  return self->hasValidRedirectUrl();
}

#endif  // QT_CONFIG(urischeme_replyhandler)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(urischeme_replyhandler)
#include <QtCore/qurl.h>

//  QOAuthUriSchemeReplyHandlerPrivate::QOAuthUriSchemeReplyHandlerPrivate()
extern "C" Q_DECL_EXPORT
QOAuthUriSchemeReplyHandlerPrivate *ritual_ZN34QOAuthUriSchemeReplyHandlerPrivateC1Ev() {
  return new QOAuthUriSchemeReplyHandlerPrivate();
}

//  reads the data member QUrl
//      QOAuthUriSchemeReplyHandlerPrivate::redirectUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_34QOAuthUriSchemeReplyHandlerPrivate11redirectUrl(
    QOAuthUriSchemeReplyHandlerPrivate *self) {
  return &self->redirectUrl;
}

//  writes the data member QUrl
//      QOAuthUriSchemeReplyHandlerPrivate::redirectUrl
extern "C" Q_DECL_EXPORT
void ritual_set_34QOAuthUriSchemeReplyHandlerPrivate11redirectUrl(
    QOAuthUriSchemeReplyHandlerPrivate *self,
    const QUrl *value) {
  self->redirectUrl = *value;
}

//  reads the data member bool
//      QOAuthUriSchemeReplyHandlerPrivate::forwardUnhandledUrls
extern "C" Q_DECL_EXPORT
bool ritual_get_34QOAuthUriSchemeReplyHandlerPrivate20forwardUnhandledUrls(
    QOAuthUriSchemeReplyHandlerPrivate *self) {
  return self->forwardUnhandledUrls;
}

//  writes the data member bool
//      QOAuthUriSchemeReplyHandlerPrivate::forwardUnhandledUrls
extern "C" Q_DECL_EXPORT
void ritual_set_34QOAuthUriSchemeReplyHandlerPrivate20forwardUnhandledUrls(
    QOAuthUriSchemeReplyHandlerPrivate *self,
    bool value) {
  self->forwardUnhandledUrls = value;
}

//  reads the data member bool QOAuthUriSchemeReplyHandlerPrivate::listening
extern "C" Q_DECL_EXPORT
bool ritual_get_34QOAuthUriSchemeReplyHandlerPrivate9listening(
    QOAuthUriSchemeReplyHandlerPrivate *self) {
  return self->listening;
}

//  writes the data member bool QOAuthUriSchemeReplyHandlerPrivate::listening
extern "C" Q_DECL_EXPORT
void ritual_set_34QOAuthUriSchemeReplyHandlerPrivate9listening(
    QOAuthUriSchemeReplyHandlerPrivate *self,
    bool value) {
  self->listening = value;
}

#endif  // QT_CONFIG(urischeme_replyhandler)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(urischeme_replyhandler)
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qabstractoauthreplyhandler_p.h> // for lcReplyHandler()
#include <QtNetworkAuth/private/qoauthurischemereplyhandler_p.h>
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtnetworkauth/src/oauth/qabstractoauthreplyhandler.cpp, line 9, as _Z14lcReplyHandlerv
inline const QLoggingCategory &lcReplyHandler()
{
    static const QLoggingCategory category("qt.networkauth.replyhandler");
    return category;
}

//  from ../qtnetworkauth/src/oauth/qoauthurischemereplyhandler.cpp, line 161, as _ZN34QOAuthUriSchemeReplyHandlerPrivate20_q_handleRedirectUrlERK4QUrl
inline bool QOAuthUriSchemeReplyHandlerPrivate::_q_handleRedirectUrl(const QUrl &url)
{
    Q_Q(QOAuthUriSchemeReplyHandler);
    // Remove the query parameters from comparison, and compare them manually (the parameters
    // of interest like 'code' and 'state' are received as query parameters and comparison
    // would always fail). Fragments are removed as some servers (eg. Reddit) seem to add some,
    // possibly for some implementation consistency with other OAuth flows where fragments
    // are actually used. Some servers (eg. Microsoft) also add an extra '/' path, so treat
    // '/' and empty paths as equal
    auto normalized = [](const QUrl &url) {
        auto normalized = url.adjusted(QUrl::RemoveQuery | QUrl::RemoveFragment);
        if (normalized.path().isEmpty())
            normalized.setPath("/"_L1);
        return normalized;
    };

    bool urlMatch = normalized(url).matches(normalized(redirectUrl), QUrl::None);

    const QUrlQuery responseQuery{url};
    if (urlMatch) {
        // Verify that query parameters that are part of redirect URL are present in redirection
        const auto registeredItems = QUrlQuery{redirectUrl}.queryItems();
        for (const auto &item: registeredItems) {
            if (!responseQuery.hasQueryItem(item.first)
                || responseQuery.queryItemValue(item.first) != item.second) {
                urlMatch = false;
                break;
            }
        }
    }

    if (!urlMatch) {
        qCDebug(lcReplyHandler(), "Url ignored");
        if (forwardUnhandledUrls) {
            // The URLs received here might be unrelated. Further, in case of "https" scheme,
            // the first request issued to the authorization server comes through here
            // (if this handler is listening)
            QDesktopServices::openUrl(url);
        }
        return false;
    }

    qCDebug(lcReplyHandler(), "Url handled");
    emit q->callbackDataReceived(url.toEncoded());

    QVariantMap resultParameters;
    const auto responseItems = responseQuery.queryItems(QUrl::FullyDecoded);
    for (const auto &item : responseItems)
        resultParameters.insert(item.first, item.second);

    emit q->callbackReceived(resultParameters);
    return true;
}

//  -----------------------------------------------------------------------

//  bool QOAuthUriSchemeReplyHandlerPrivate::_q_handleRedirectUrl(const QUrl
//      &url)
extern "C" Q_DECL_EXPORT
bool ritual_ZN34QOAuthUriSchemeReplyHandlerPrivate20_q_handleRedirectUrlERK4QUrl(
    QOAuthUriSchemeReplyHandlerPrivate *self,
    const QUrl *url) {
  return self->_q_handleRedirectUrl(*url);
}

#endif  // QT_CONFIG(urischeme_replyhandler)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(urischeme_replyhandler)

//  the QMetaType of QOAuthUriSchemeReplyHandlerPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOAuthUriSchemeReplyHandlerPrivate() {
  return new QMetaType(QMetaType::fromType<QOAuthUriSchemeReplyHandlerPrivate>());
}

#endif  // QT_CONFIG(urischeme_replyhandler)
