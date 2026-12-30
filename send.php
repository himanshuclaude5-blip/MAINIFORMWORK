<?php
// Emails the website's enquiry and careers forms. Upload this file beside contact.html.

// ---------------------------------------------------------------- settings
$recipients = array(
    'enquiry' => 'info@mcepl.com',   // where contact page enquiries go
    'career'  => 'info@mcepl.com',   // where job applications go
);
$from       = 'website@mainiformwork.com';  // must be an address on this website's domain
$max_cv     = 5 * 1024 * 1024;              // bytes

// ---------------------------------------------------------------- what each form sends
// field name => array(label in the email, required, longest allowed)
$forms = array(
    'enquiry' => array(
        'subject' => 'Website enquiry',
        'fields'  => array(
            'Name'     => array('Name', true, 100),
            'Company'  => array('Company', false, 150),
            'Phone'    => array('Phone', true, 40),
            'Email'    => array('Email', true, 150),
            'Interest' => array('Interested in', false, 100),
            'Message'  => array('Project details', true, 5000),
        ),
    ),
    'career' => array(
        'subject' => 'Job application',
        'fields'  => array(
            'Name'       => array('Name', true, 100),
            'Phone'      => array('Phone', true, 40),
            'Email'      => array('Email', true, 150),
            'Position'   => array('Position of interest', false, 150),
            'Experience' => array('Years of experience', false, 40),
            'Skills'     => array('Key skills', false, 3000),
        ),
    ),
);

// Answers the page's script with JSON, or shows a plain page if scripts are off.
function reply($ok, $message, $status = 200)
{
    http_response_code($status);
    $accept = isset($_SERVER['HTTP_ACCEPT']) ? $_SERVER['HTTP_ACCEPT'] : '';
    if (strpos($accept, 'application/json') !== false) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(array('ok' => $ok, 'message' => $message));
    } else {
        header('Content-Type: text/html; charset=utf-8');
        echo '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            . '<title>MAINI Formwork</title><body style="font:1.1rem/1.6 sans-serif;max-width:34rem;margin:3rem auto;padding:0 1rem">'
            . '<p>' . htmlspecialchars($message, ENT_QUOTES, 'UTF-8') . '</p><p><a href="javascript:history.back()">Go back</a></p>';
    }
    exit;
}

// One trimmed line of text: no line breaks, so it cannot add email headers.
function one_line($value)
{
    return trim(preg_replace('/[\r\n\t\0]+/', ' ', $value));
}

if (!isset($_SERVER['REQUEST_METHOD']) || $_SERVER['REQUEST_METHOD'] !== 'POST') {
    reply(false, 'Please use the form on the website.', 405);
}
if (empty($_POST) && !empty($_SERVER['CONTENT_LENGTH'])) {
    reply(false, 'That upload is too large. Please attach a smaller file.', 413);
}

$type = isset($_POST['form']) && is_string($_POST['form']) ? $_POST['form'] : '';
if (!isset($forms[$type])) {
    reply(false, 'Please use the form on the website.', 400);
}

// Spam trap: people never see this field, so anything in it came from a bot.
if (!empty($_POST['url_confirm'])) {
    reply(true, 'Thank you. Your details have been sent.');
}

// ---------------------------------------------------------------- read and check the fields
$values = array();
foreach ($forms[$type]['fields'] as $key => $rule) {
    list($label, $required, $longest) = $rule;
    $value = isset($_POST[$key]) && is_string($_POST[$key]) ? trim($_POST[$key]) : '';
    if ($required && $value === '') {
        reply(false, 'Please fill in: ' . $label . '.', 400);
    }
    if (strlen($value) > $longest * 4) {   // up to four bytes per character
        reply(false, $label . ' is too long.', 400);
    }
    $values[$key] = $value;
}
if (!filter_var($values['Email'], FILTER_VALIDATE_EMAIL)) {
    reply(false, 'Please check your email address.', 400);
}

// ---------------------------------------------------------------- the CV
$cv = null;
if ($type === 'career') {
    $file  = isset($_FILES['CV']) ? $_FILES['CV'] : null;
    $error = $file && is_int($file['error']) ? $file['error'] : UPLOAD_ERR_NO_FILE;
    if ($error === UPLOAD_ERR_INI_SIZE || $error === UPLOAD_ERR_FORM_SIZE) {
        reply(false, 'Your CV file is too large. Please attach a smaller one.', 413);
    }
    if ($error === UPLOAD_ERR_NO_FILE) {
        reply(false, 'Please attach your CV.', 400);
    }
    if ($error !== UPLOAD_ERR_OK || !is_uploaded_file($file['tmp_name'])) {
        reply(false, 'Your CV did not upload. Please try again.', 400);
    }
    if ($file['size'] > $max_cv) {
        reply(false, 'Your CV must be 5 MB or smaller.', 413);
    }
    // Check both the file name and the first bytes of the file.
    $types = array(
        'pdf'  => array('%PDF', 'application/pdf'),
        'doc'  => array("\xD0\xCF\x11\xE0", 'application/msword'),
        'docx' => array("PK\x03\x04", 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'),
    );
    $extension = strtolower(pathinfo($file['name'], PATHINFO_EXTENSION));
    $data      = file_get_contents($file['tmp_name']);
    if (!isset($types[$extension]) || $data === false || strpos($data, $types[$extension][0]) !== 0) {
        reply(false, 'Please attach your CV as a PDF or Word file.', 400);
    }
    $safe_name = preg_replace('/[^A-Za-z0-9_-]+/', '-', one_line($values['Name']));
    $cv = array(
        'name' => 'CV-' . (trim($safe_name, '-') !== '' ? trim($safe_name, '-') : 'applicant') . '.' . $extension,
        'mime' => $types[$extension][1],
        'data' => $data,
    );
}

// ---------------------------------------------------------------- no more than 5 messages in 10 minutes per visitor
$ip     = isset($_SERVER['REMOTE_ADDR']) ? $_SERVER['REMOTE_ADDR'] : '';
$log    = sys_get_temp_dir() . '/maini-form-' . md5($ip);
$recent = array();
foreach (explode(',', (string) @file_get_contents($log)) as $time) {
    if ((int) $time > time() - 600) {
        $recent[] = (int) $time;
    }
}
if (count($recent) >= 5) {
    reply(false, 'You have sent several messages. Please try again in a few minutes.', 429);
}

// ---------------------------------------------------------------- build and send
$subject = $forms[$type]['subject'];
if (!empty($values['Interest'])) {
    $subject .= ' - ' . one_line($values['Interest']);
}
$subject .= ' from ' . one_line($values['Name']);

$body = '';
foreach ($forms[$type]['fields'] as $key => $rule) {
    if ($values[$key] !== '') {
        $body .= $rule[0] . ': ' . $values[$key] . "\n";
    }
}

$headers = array(
    'From: MAINI website <' . $from . '>',
    'Reply-To: ' . $values['Email'],
    'MIME-Version: 1.0',
);
$text = "Content-Type: text/plain; charset=UTF-8\r\n"
    . "Content-Transfer-Encoding: base64\r\n\r\n"
    . chunk_split(base64_encode($body));

if ($cv === null) {
    list($text_headers, $content) = explode("\r\n\r\n", $text, 2);
    $headers = array_merge($headers, explode("\r\n", $text_headers));
} else {
    $boundary  = 'maini-' . md5(uniqid('', true));
    $headers[] = 'Content-Type: multipart/mixed; boundary="' . $boundary . '"';
    $content   = '--' . $boundary . "\r\n" . $text . "\r\n"
        . '--' . $boundary . "\r\n"
        . 'Content-Type: ' . $cv['mime'] . '; name="' . $cv['name'] . "\"\r\n"
        . "Content-Transfer-Encoding: base64\r\n"
        . 'Content-Disposition: attachment; filename="' . $cv['name'] . "\"\r\n\r\n"
        . chunk_split(base64_encode($cv['data'])) . "\r\n"
        . '--' . $boundary . "--\r\n";
}

$sent = mail(
    $recipients[$type],
    '=?UTF-8?B?' . base64_encode($subject) . '?=',
    $content,
    implode("\r\n", $headers),
    '-f' . $from
);
if (!$sent) {
    reply(false, 'We could not send this just now. Please email ' . $recipients[$type] . ' instead.', 500);
}

$recent[] = time();
@file_put_contents($log, implode(',', $recent), LOCK_EX);
reply(true, 'Thank you. Your details have been sent.');
